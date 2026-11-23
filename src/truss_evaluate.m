function r = truss_evaluate(model,x,projectToDesignSpace)
%TRUSS_EVALUATE FE analysis, weight, and per-load-case feasibility report.
% r.g <= 0 means ALL displacement and tension/compression stress limits pass.
% r.fitness retains the legacy static quadratic penalty, not the actual weight.
if nargin<3, projectToDesignSpace=true; end
if projectToDesignSpace
    areas=truss_project(model,x);
else
    areas=x(:);
end
assert(numel(areas)==model.nGroups, 'Wrong number of design variables.');
assert(all(areas>0), 'Bar areas must be strictly positive.');
r.areas=areas;
r.weight=model.weightPerGroup'*areas;
r.fitness=inf;
r.feasible=false;
r.maxViolation=inf;
r.violation=inf;
r.areasAllowed=true;
if ~isempty(model.allowedAreas)
    for j=1:numel(areas)
        r.areasAllowed=r.areasAllowed && any(abs(areas(j)-model.allowedAreas(:))<1e-9);
    end
end
nFree=numel(model.freeDOF);
K=reshape(model.basisK*areas,nFree,nFree);
K=(K+K')/2; % eliminate only floating-point assembly asymmetry
[Chol,p]=chol(K);
if p~=0
    r.displacement=nan(model.nDOF,model.nCases);
    r.stress=nan(model.nBar,model.nCases);
    r.g=inf(model.nCases*3,1);
    r.maxDisplacement=inf(model.nCases,1);
    r.maxAbsStress=inf(model.nCases,1);
    r.maxTensileStress=inf(model.nCases,1);
    r.maxCompressiveStress=inf(model.nCases,1);
    return;
end
uf=Chol\(Chol'\model.freeLoads);
r.displacement=zeros(model.nDOF,model.nCases);
r.displacement(model.freeDOF,:)=uf;
r.stress=model.stressOpFree*uf;
r.maxDisplacement=max(abs(r.displacement),[],1)';
r.maxAbsStress=max(abs(r.stress),[],1)';
r.maxTensileStress=max(max(r.stress,[],1),0)';
r.maxCompressiveStress=max(max(-r.stress,[],1),0)';
g=zeros(3*model.nCases,1);
for c=1:model.nCases
    if isfinite(model.maxDisplacement)
        g(3*c-2)=r.maxDisplacement(c)/model.maxDisplacement-1;
    else
        g(3*c-2)=-1;
    end
    g(3*c-1)=max(r.stress(:,c)./model.stressTensionLimit)-1;
    g(3*c)=max(-r.stress(:,c)./model.stressCompressionLimit)-1;
end
r.g=g;
r.maxViolation=max([0;g]);
r.violation=sum(max(g,0));
r.feasible=(r.maxViolation<=1e-8) && r.areasAllowed;
% The original code uses (1+sum(g+))^2, which differs from Eq. (3)
% if the manuscript's epsilon is interpreted literally as exponent 1.
r.fitness=r.weight*(1+r.violation)^2;
end
