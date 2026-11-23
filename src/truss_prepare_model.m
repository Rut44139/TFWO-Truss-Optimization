function model = truss_prepare_model(model)
%TRUSS_PREPARE_MODEL Precompute exact linear truss FE operators by area group.
% The inputs must use a consistent force/stress unit system:
% 10/25/72: lb, psi, in; 200: kip, ksi, in; density: lb/in^3.
[nNodes, nd] = size(model.nodes);
nBars = size(model.elements,1);
nDOF = nd*nNodes;
ng = max(model.group);
assert(size(model.elements,2)==2, 'Member connectivity must be nBar-by-2.');
assert(numel(model.group)==nBars, 'Wrong number of member groups.');
assert(size(model.loads,1)==nDOF, 'Load matrix dimensions are incorrect.');
assert(all(model.elements(:)>0) && all(model.elements(:)<=nNodes), 'Node index out of range.');
assert(all(model.group>=1) && all(model.group<=ng), 'Group index out of range.');

fixed = zeros(numel(model.fixedNodes)*nd,1);
for j=1:numel(model.fixedNodes)
    fixed((j-1)*nd+(1:nd))=(model.fixedNodes(j)-1)*nd+(1:nd);
end
model.fixedDOF = unique(fixed);
model.freeDOF = setdiff((1:nDOF)',model.fixedDOF);
nFree = numel(model.freeDOF);
model.nGroups = ng;
model.nDOF = nDOF;
model.nBar = nBars;
model.nCases = size(model.loads,2);
model.basisK = zeros(nFree*nFree,ng);
model.groupLengths = zeros(ng,1);
model.stressOpFree = sparse(nBars,nFree);
indexFree = zeros(nDOF,1);
indexFree(model.freeDOF)=1:nFree;
for e=1:nBars
    nodes = model.elements(e,:);
    dx = model.nodes(nodes(2),:)-model.nodes(nodes(1),:);
    L = sqrt(sum(dx.^2));
    assert(L>0, 'Zero-length element; verify nodal coordinates.');
    n = dx/L;
    gdof = [(nodes(1)-1)*nd+(1:nd), (nodes(2)-1)*nd+(1:nd)];
    q = [-n,n];
    local = model.E/L * (q'*q);
    iFree = indexFree(gdof);
    select = find(iFree>0);
    m = model.group(e);
    km = reshape(model.basisK(:,m),nFree,nFree);
    km(iFree(select),iFree(select)) = km(iFree(select),iFree(select)) + local(select,select);
    model.basisK(:,m) = km(:);
    model.stressOpFree(e,iFree(select)) = model.E/L*q(select);
    model.groupLengths(m)=model.groupLengths(m)+L;
end
model.weightPerGroup = model.rho*model.groupLengths;
model.freeLoads = model.loads(model.freeDOF,:);
assert(all(model.stressTensionLimit>0) && all(model.stressCompressionLimit>0));
end
