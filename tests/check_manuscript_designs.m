function check_manuscript_designs()
%CHECK_MANUSCRIPT_DESIGNS Test the accepted designs without projection.
root=fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root,'src'),fullfile(root,'benchmarks'));
for which={'10','25','200','72'}
    tag=which{1};
    model=feval(['truss',tag]);
    file=fullfile(root,'results','reference_results',['best_areas_truss',tag,'.csv']);
    areas=csvread(file,1,1);
    assert(isequal(size(areas),size(model.manuscriptAreas)));
    assert(max(abs(areas-model.manuscriptAreas))<1e-12,'Reference area mismatch');
    assert(all(areas>=model.areaMin & areas<=model.areaMax),'Area outside bounds');
    report=truss_evaluate(model,model.manuscriptAreas,false);
    truss_print_report(model,report);
    assert(report.areasAllowed && report.feasible,'Manuscript design failed the FE check');
end
fprintf('Verified all four accepted designs under the specified load cases.\n');
end
