function test_fem_analytic()
%TEST_FEM_ANALYTIC Compare the FE solver with an exactly solvable 2-bar V truss.
% Supports at nodes 1 and 2, a vertical unit load at node 3.
root=fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root,'src'));
model.name='two-bar analytic V truss';
model.id='analytic';
model.nodes=[-1 0; 1 0; 0 1];
model.elements=[1 3; 2 3];
model.group=[1;1];
model.E=1000;
model.rho=1;
model.stressTensionLimit=[1e6;1e6];
model.stressCompressionLimit=[1e6;1e6];
model.maxDisplacement=inf;
model.fixedNodes=[1 2];
model.areaMin=1;
model.areaMax=1;
model.allowedAreas=[];
model.manuscriptAreas=1;
model.units='psi';
model.loads=zeros(6,1);
model.loads(6)=-1;
model=truss_prepare_model(model);
r=truss_evaluate(model,1);
assert(abs(r.weight-2*sqrt(2))<1e-11);
assert(abs(r.displacement(6)+sqrt(2)/1000)<1e-11);
assert(abs(r.stress(1)+1/sqrt(2))<1e-11);
assert(abs(r.stress(2)+1/sqrt(2))<1e-11);
assert(r.feasible);
fprintf('PASS: independent two-bar truss weight, displacement, stresses.\n');
end
