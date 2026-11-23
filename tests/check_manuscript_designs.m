function check_manuscript_designs()
%CHECK_MANUSCRIPT_DESIGNS Evaluate published areas WITHOUT silently snapping.
root=fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root,'src'),fullfile(root,'benchmarks'));
for which={'10','25','200','72'}
    model=feval(['truss',which{1}]);
    fprintf('\n=== Manuscript design: %s ===\n',model.name);
    original=truss_evaluate(model,model.manuscriptAreas,false);
    truss_print_report(model,original);
    if ~original.areasAllowed
        fprintf('Projection to allowed cross-sectional areas changes the design:\n');
        modified=truss_evaluate(model,model.manuscriptAreas,true);
        truss_print_report(model,modified);
    end
end
fprintf('\nThese are NOT new TFWO optimization results.\n');
end
