function test_reference_results()
%TEST_REFERENCE_RESULTS Check reference areas and all load-case FE responses.
root=fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root,'src'),fullfile(root,'benchmarks'));
dataDir=fullfile(root,'results','reference_results');
ids={'10','25','200','72'};
weights=[5061.284410862447,545.3658391369313,28316.008692791977,392.5840889816492];
for k=1:numel(ids)
    tag=ids{k};
    model=feval(['truss' tag]);
    file=fullfile(dataDir,['best_areas_truss' tag '.csv']);
    A=csvread(file,1,1);
    r=truss_evaluate(model,A,false);
    assert(abs(r.weight-weights(k))<1e-3, 'Reference weight mismatch');
    assert(r.areasAllowed, 'The reported area vector is outside the available design set');
    assert(r.feasible && r.maxViolation<=1e-8, 'Reference design violates constraints');
    fprintf('Reference FE verification passed for %s-bar truss, W=%.6f lb.\n',tag,r.weight);
end
end
