function test_models()
%TEST_MODELS Source and benchmark sanity checks (MATLAB must run these).
root=fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root,'src'),fullfile(root,'benchmarks'));
for name={'10','25','200','72'}
    model=feval(['truss',name{1}]);
    assert(model.nBar==str2double(name{1}));
    assert(all(model.group>=1) && max(model.group)==model.nGroups);
    assert(size(model.loads,2)==model.nCases);
    assert(all(isfinite(model.groupLengths)) && all(model.groupLengths>0));
    a=ones(model.nGroups,1)*model.areaMax;
    r=truss_evaluate(model,a);
    assert(isfinite(r.weight) && all(isfinite(r.displacement(:))) && all(isfinite(r.stress(:))));
    assert(numel(r.g)==3*model.nCases);
    fprintf('Passed: %s, %d members, %d load cases.\n',model.name,model.nBar,model.nCases);
end
m10=truss10(); assert(abs(m10.loads(4)+100000)<1e-8);
m25=truss25(); assert(m25.nGroups==8 && m25.nCases==2);
assert(m25.nodes(1,1)==-37.5);
assert(m25.stressCompressionLimit(18)==6959);
m200=truss200(); assert(m200.nCases==3 && m200.nodes(39,1)==600);
assert(norm(m200.loads(:,3)-m200.loads(:,1)-m200.loads(:,2))<1e-9);
m72=truss72(); assert(m72.nCases==2 && ~any(abs(m72.allowedAreas-1.13)<1e-10));
assert(abs(m72.manuscriptAreas(5)-1.457)<1e-12);
assert(isequal(truss_project(m72,m72.manuscriptAreas),m72.manuscriptAreas));
% Exercise rejection and projection using a separate off-catalogue test value.
trial=m72.manuscriptAreas;
trial(5)=1.13;
outside=truss_evaluate(m72,trial,false);
assert(~outside.areasAllowed && ~outside.feasible);
projected=truss_project(m72,trial);
assert(abs(projected(5)-1.228)<1e-12);
inside=truss_evaluate(m72,projected,false);
assert(inside.areasAllowed);
fprintf('Core benchmark and projection assertions passed.\n');
end
