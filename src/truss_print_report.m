function truss_print_report(model,r)
%TRUSS_PRINT_REPORT Audit design under every load case, no rounding of areas.
fprintf('\n%s | design weight = %.6f lb | penalized fitness = %.6f\n',model.name,r.weight,r.fitness);
if r.feasible
    fprintf('FEASIBLE under all %d load cases and discrete constraints.\n',model.nCases);
else
    fprintf('NOT VERIFIED AS FEASIBLE: max normalized violation = %.6g.\n',r.maxViolation);
end
if ~r.areasAllowed
    fprintf('WARNING: at least one area is not in the permitted discrete set.\n');
end
fprintf('Case       Max |U| (in)    Max |stress| (%s)    Max tensile    Max compression\n',model.units);
for c=1:model.nCases
    fprintf('%-10d %14.6f %18.6f %14.6f %16.6f\n', c, ...
        r.maxDisplacement(c),r.maxAbsStress(c),r.maxTensileStress(c),r.maxCompressiveStress(c));
end
end
