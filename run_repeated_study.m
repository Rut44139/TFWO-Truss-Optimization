function summary=run_repeated_study(which,nRuns)
%RUN_REPEATED_STUDY Run independent seeded TFWO studies, report only feasible results.
% Intended for rechecking the manuscript's 20-run best/mean/variance claims.
if nargin<2, nRuns=20; end
summary=nan(nRuns,5);
for j=1:nRuns
    fprintf('\n=== %s bar: independent run %d / %d ===\n',char(which),j,nRuns);
    r=run_benchmark(which,struct('seed',j,'verbose',false));
    summary(j,:)=[j,r.bestFeasibleWeight,r.bestFitness,r.evaluations,r.settings.maxIter];
end
root=fileparts(mfilename('fullpath'));
out=fullfile(root,'results','generated');
if ~exist(out,'dir'),mkdir(out);end
csvwrite(fullfile(out,sprintf('truss%s_repeated_summary.csv',char(which))),summary);
valid=isfinite(summary(:,2));
if any(valid)
    fprintf('Feasible designs in %d/%d runs. Best = %.6f lb, mean over feasible runs = %.6f lb\n', ...
        sum(valid),nRuns,min(summary(valid,2)),mean(summary(valid,2)));
else
    fprintf('No feasible designs found; DO NOT compare penalized fitness to literature weights.\n');
end
end
