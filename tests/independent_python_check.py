"""Optional numerical cross-check independent of MATLAB. Requires NumPy.

Checks the accepted designs using full-precision areas without projection.
This is NOT an execution of the MATLAB TFWO optimizer.
"""
from pathlib import Path
import json,csv
import numpy as np

BASE=Path(__file__).resolve().parents[1]


def check(tag, area_override=None, *, return_fields=False):
    m=json.loads((BASE/'docs'/f'truss{tag}_input_manifest.json').read_text())
    xyz=np.asarray(m['nodes'],float); conn=np.asarray(m['elements'],int)-1
    groups=np.asarray(m['group'],int)-1; a=np.asarray(m['a'] if area_override is None else area_override,float)
    if a.shape != (groups.max()+1,) or not np.isfinite(a).all() or (a<=0).any():
        raise ValueError(f"{tag}-bar: expected one positive finite area per group")
    ndim=xyz.shape[1]; ndof=xyz.shape[0]*ndim
    lengths=np.linalg.norm(xyz[conn[:,1]]-xyz[conn[:,0]],axis=1)
    assert np.all(lengths>0)
    dirs=(xyz[conn[:,1]]-xyz[conn[:,0]])/lengths[:,None]
    k=np.zeros((ndof,ndof)); stressOp=np.zeros((len(conn),ndof))
    for i, (n1,n2) in enumerate(conn):
        ids=np.r_[np.arange(ndim*n1,ndim*(n1+1)),np.arange(ndim*n2,ndim*(n2+1))]
        q=np.r_[-dirs[i],dirs[i]]
        k[np.ix_(ids,ids)]+=m['E']*a[groups[i]]/lengths[i]*np.outer(q,q)
        stressOp[i,ids]=m['E']/lengths[i]*q
    fix=np.concatenate([np.arange(ndim*(node-1),ndim*node) for node in m['fix']])
    free=np.setdiff1d(np.arange(ndof),fix)
    force=np.zeros((ndof, 3 if tag=='200' else 2 if tag in ('25','72') else 1))
    if tag=='10':
        force[2*2-1,0]=-1e5;force[2*4-1,0]=-1e5
    if tag=='25':
        force[0:3,0]=[0,20000,-5000];force[3:6,0]=[0,-20000,-5000]
        force[0:3,1]=[1000,10000,-5000];force[3:6,1]=[0,10000,-5000]
        force[(3-1)*3:(3-1)*3+3,1]=[500,0,0];force[(6-1)*3:(6-1)*3+3,1]=[500,0,0]
    if tag=='72':
        force[(17-1)*3:17*3,0]=[5000,5000,-5000]
        for n in (17,18,19,20):force[3*n-1,1]=-5000
    if tag=='200':
        px=[1,6,15,20,29,34,43,48,57,62,71]
        py=[1,2,3,4,5,6,8,10,12,14,15,16,17,18,19,20,22,24,26,28,29,30,31,32,33,34,36,38,40,42,43,44,45,46,47,48,50,52,54,56,57,58,59,60,61,62,64,66,68,70,71,72,73,74,75]
        for n in px:force[2*n-2,0]=1
        for n in py:force[2*n-1,1]=-10
        force[:,2]=force[:,0]+force[:,1]
    u=np.zeros_like(force)
    u[free]=np.linalg.solve(k[np.ix_(free,free)],force[free])
    stress=stressOp@u
    if not (np.isfinite(stress).all() and np.isfinite(u).all()):
        raise ValueError(f"{tag}-bar: nonfinite FE response")
    wt=float(np.sum(np.asarray(m['rho'])*lengths*a[groups]))
    limitsT=np.asarray(m['stress_t']);limitsC=np.asarray(m['stress_c'])
    rows=[]
    for j in range(force.shape[1]):
        ug=float(np.max(abs(u[:,j])))
        maxsig=float(np.max(abs(stress[:,j])))
        gT=float(np.max(stress[:,j]/limitsT)-1)
        gC=float(np.max(-stress[:,j]/limitsC)-1)
        gU=(ug/m['disp']-1) if m['disp'] is not None else -1
        rows.append({'case':j+1,'maximum_displacement_in':ug,'maximum_absolute_stress':maxsig,'maximum_tension_ratio':1+gT,'maximum_compression_ratio':1+gC,'maximum_displacement_ratio':1+gU,'max_constraint_violation':max(0,gT,gC,gU)})
    allowed=m['options']
    discrete_ok=not allowed or all(any(abs(v-option)<1e-9 for option in allowed) for v in a)
    within_bounds=bool(((a>=m['minA']) & (a<=m['maxA'])).all())
    result = dict(benchmark=tag, weight_lb=wt, stress_unit=m['unit'],
                  discrete_allowed=discrete_ok, within_bounds=within_bounds,
                  feasible=bool(discrete_ok and within_bounds and all(
                      row['max_constraint_violation']<=1e-8 for row in rows)),
                  cases=rows, rows=len(conn), dofs=ndof)
    if return_fields:
        return result, u, stress
    return result


def verified_results():
    """Validate each selected area vector and all responses before writing any report."""
    ref = BASE / "results" / "reference_results"
    with (ref / "independent_feasibility_verification.csv").open() as f:
        targets = list(csv.DictReader(f))
    results = []
    for tag, seed in (("10", 9), ("25", 10), ("200", 12), ("72", 2)):
        with (ref / f"best_areas_truss{tag}.csv").open() as f:
            areas = [float(row["Area_in2"]) for row in csv.DictReader(f)]
        manifest = json.loads((BASE / "docs" / f"truss{tag}_input_manifest.json").read_text())
        if areas != manifest["a"]:
            raise ValueError(f"{tag}-bar: mismatched area vectors")
        r, u, stress = check(tag, areas, return_fields=True)
        refs = [t for t in targets if t["benchmark"]==tag and int(t["seed"])==seed]
        if not r["feasible"] or len(refs)!=len(r["cases"]):
            raise ValueError(f"{tag}-bar: infeasible design or missing reference cases")
        for j, (case, target) in enumerate(zip(r["cases"], refs)):
            if int(target["load_case"]) != j+1 or target["stress_units"] != r["stress_unit"]:
                raise ValueError(f"{tag}-bar: inconsistent load case or stress units")
            case["maximum_tensile_stress"] = float(max(0, stress[:, j].max()))
            case["maximum_compressive_stress"] = float(max(0, -stress[:, j].min()))
            # These reference CSV columns have ten significant digits.
            actual = [r["weight_lb"], case["maximum_displacement_in"],
                      case["maximum_tensile_stress"], case["maximum_compressive_stress"],
                      case["maximum_tension_ratio"], case["maximum_compression_ratio"],
                      case["maximum_displacement_ratio"]]
            keys = ("weight_lb", "max_displacement_in", "maximum_tension_stress",
                    "maximum_compression_stress", "tension_utilization",
                    "compression_utilization", "displacement_utilization")
            np.testing.assert_allclose(actual, [float(target[k]) for k in keys],
                                       rtol=1e-8, atol=1e-10, err_msg=f"{tag}-bar LC{j+1}")
        r.update(seed=seed, verification_status="verified")
        results.append(r)
    return results


def main():
    data = verified_results()
    folder = BASE / "results" / "generated"
    folder.mkdir(parents=True, exist_ok=True)
    stem = folder / "independent_check_verified_manuscript"
    stem.with_suffix(".json").write_text(json.dumps(data, indent=2, allow_nan=False)+"\n")
    with stem.with_suffix(".csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["benchmark","weight_lb","discrete_allowed","all_constraints_feasible",
                    "load_case","max_abs_displacement_in","max_abs_stress","max_tension_ratio",
                    "max_compression_ratio","max_displacement_ratio","seed","stress_unit",
                    "max_tensile_stress","max_compressive_stress","max_constraint_violation",
                    "verification_status"])
        for r in data:
            for c in r["cases"]:
                w.writerow([r["benchmark"], r["weight_lb"], r["discrete_allowed"], r["feasible"],
                            c["case"], c["maximum_displacement_in"], c["maximum_absolute_stress"],
                            c["maximum_tension_ratio"], c["maximum_compression_ratio"],
                            c["maximum_displacement_ratio"], r["seed"], r["stress_unit"],
                            c["maximum_tensile_stress"], c["maximum_compressive_stress"],
                            c["max_constraint_violation"], r["verification_status"]])
            print(f"Verified {r['benchmark']}-bar seed {r['seed']}: {r['weight_lb']:.6f} lb")


if __name__ == "__main__":
    main()
