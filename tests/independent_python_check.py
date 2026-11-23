"""Optional numerical cross-check independent of MATLAB. Requires NumPy.

Reads the immutable input manifests and assesses each manuscript-reported design.
This is NOT an execution of the MATLAB TFWO optimizer.
"""
from pathlib import Path
import json,csv
import numpy as np

BASE=Path(__file__).resolve().parents[1]


def check(tag, area_override=None):
    m=json.loads((BASE/'docs'/f'truss{tag}_input_manifest.json').read_text())
    xyz=np.asarray(m['nodes'],float); conn=np.asarray(m['elements'],int)-1
    groups=np.asarray(m['group'],int)-1; a=np.asarray(m['a'] if area_override is None else area_override,float)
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
    allowed=m['options'];discrete_ok=not allowed or all(any(abs(v-allowed_i)<1e-8 for allowed_i in allowed) for v in a)
    return dict(benchmark=tag,weight_lb=wt,discrete_allowed=discrete_ok,feasible=(discrete_ok and all(row['max_constraint_violation']<=1e-8 for row in rows)),cases=rows,rows=len(conn),dofs=ndof)


def main():
    data=[check(tag) for tag in ('10','25','200','72')]
    out=BASE/'results'/'independent_check_unverified_manuscript.json'
    out.write_text(json.dumps(data,indent=2)+'\n')
    with (BASE/'results'/'independent_check_unverified_manuscript.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['benchmark','weight_lb','discrete_allowed','all_constraints_feasible','load_case','max_abs_displacement_in','max_abs_stress','max_tension_ratio','max_compression_ratio','max_displacement_ratio'])
        for r in data:
            for lc in r['cases']:
                w.writerow([r['benchmark'],f"{r['weight_lb']:.6f}",r['discrete_allowed'],r['feasible'],lc['case'],f"{lc['maximum_displacement_in']:.8f}",f"{lc['maximum_absolute_stress']:.8f}",f"{lc['maximum_tension_ratio']:.8f}",f"{lc['maximum_compression_ratio']:.8f}",f"{lc['maximum_displacement_ratio']:.8f}"])
    for r in data:
        print(f"{r['benchmark']} bar: Weight = {r['weight_lb']:.4f} lb, allowed areas = {r['discrete_allowed']}, feasible = {r['feasible']}")
        for lc in r['cases']:
            print(f"  LC{lc['case']}: |u|max = {lc['maximum_displacement_in']:.6g} in, |stress|max = {lc['maximum_absolute_stress']:.6g} {('ksi' if r['benchmark']=='200' else 'psi')}, violation={lc['max_constraint_violation']:.4g}")

if __name__=='__main__':main()
