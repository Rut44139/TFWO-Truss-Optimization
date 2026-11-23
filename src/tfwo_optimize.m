function result = tfwo_optimize(model,options)
%TFWO_OPTIMIZE Corrected, reproducible TFWO truss sizing search.
% In contrast to the legacy code, every evaluation uses the SAME projected
% design for fitness, weight, and constraint verification. This source is a
% reconstructed implementation; it is not an execution-validated replica.
if nargin<2, options=struct(); end
if ~isfield(options,'nWh'), options.nWh=3; end
if ~isfield(options,'nObW'), options.nObW=10; end
if ~isfield(options,'maxIter'), options.maxIter=100; end
if ~isfield(options,'seed'), options.seed=1; end
if ~isfield(options,'verbose'), options.verbose=true; end
assert(options.nWh>=2 && options.nObW>=1);
rng(options.seed,'twister');
nWh=options.nWh;
nObW=options.nObW;
nPop=nWh*(nObW+1);
nVar=model.nGroups;
pos=bsxfun(@plus,model.areaMin,(model.areaMax-model.areaMin)*rand(nPop,nVar));
fitness=inf(nPop,1);
phase=zeros(nPop,1);
feCount=0;
bestFeasibleWeight=inf;
bestFeasibleAreas=[];
bestGlobalFitness=inf;
bestGlobalAreas=[];
for k=1:nPop
    fitness(k)=evaluate(pos(k,:));
end
[fitness,ix]=sort(fitness);
pos=pos(ix,:);
% Reassign all remaining particles into fixed whirlpool groups.
perm=randperm(nPop-nWh)+nWh;
pos=[pos(1:nWh,:);pos(perm,:)];
fitness=[fitness(1:nWh);fitness(perm,:)];
leader=1:nWh;
history=zeros(options.maxIter,4);
for iter=1:options.maxIter
    for w=1:nWh
        ids=nWh+(w-1)*nObW+(1:nObW);
        others=leader(leader~=w);
        for j=ids
            score=zeros(numel(others),1);
            for z=1:numel(others)
                o=others(z);
                score(z)=abs(fitness(o))*sqrt(abs(sum(pos(o,:))-sum(pos(j,:))));
            end
            [~,n]=min(score);[~,f]=max(score);
            d=rand(1,nVar).*(pos(others(n),:)-pos(j,:));
            d2=rand(1,nVar).*(pos(others(f),:)-pos(j,:));
            phase(j)=phase(j)+rand*rand*pi;
            C=cos(phase(j));S=sin(phase(j));
            movement=(C*d-S*d2)*(1+abs(C*S));
            trial=clamp(pos(w,:)-movement);
            candidateFitness=evaluate(trial);
            if candidateFitness<=fitness(j)
                pos(j,:)=trial;fitness(j)=candidateFitness;
            end
            % Rare random reinitialization of a single component.
            FE=(abs(C^2*S^2))^2;
            if rand<FE
                trial=pos(j,:);
                k=randi(nVar);
                trial(k)=model.areaMin+(model.areaMax-model.areaMin)*rand;
                fitness(j)=evaluate(trial);
                pos(j,:)=trial;
            end
        end
    end
    % Interactions between whirlpool centers.
    for w=1:nWh
        others=leader(leader~=w);
        score=zeros(numel(others),1);
        for z=1:numel(others)
            o=others(z);
            score(z)=abs(fitness(o))*abs(sum(pos(o,:))-sum(pos(w,:)));
        end
        [~,k]=min(score);
        other=others(k);
        phase(w)=phase(w)+rand*rand*pi;
        factor=abs(cos(phase(w))+sin(phase(w)));
        trial=clamp(pos(other,:)-factor*rand(1,nVar).*(pos(other,:)-pos(w,:)));
        candidateFitness=evaluate(trial);
        if candidateFitness<=fitness(w)
            pos(w,:)=trial;fitness(w)=candidateFitness;
        end
    end
    % Promote best object of each whirlpool, preserving its former leader.
    for w=1:nWh
        ids=nWh+(w-1)*nObW+(1:nObW);
        [bestCost,b]=min(fitness(ids));
        j=ids(b);
        if bestCost<fitness(w)
            tempPosition=pos(w,:);pos(w,:)=pos(j,:);pos(j,:)=tempPosition;
            tempFitness=fitness(w);fitness(w)=fitness(j);fitness(j)=tempFitness;
        end
    end
    history(iter,:)=[iter,bestGlobalFitness,bestFeasibleWeight,feCount];
    if options.verbose && (iter==1 || mod(iter,10)==0 || iter==options.maxIter)
        fprintf('Iteration %d: fitness %.6f, best feasible weight %.6f, FE calls %d\n', ...
            iter,bestGlobalFitness,bestFeasibleWeight,feCount);
    end
end
result.model=model.name;
result.seed=options.seed;
result.settings=options;
result.evaluations=feCount;
result.history=history;
result.bestFitness=bestGlobalFitness;
result.bestPenalizedAreas=bestGlobalAreas;
result.bestPenalizedReport=truss_evaluate(model,bestGlobalAreas);
result.bestFeasibleWeight=bestFeasibleWeight;
result.bestFeasibleAreas=bestFeasibleAreas;
if ~isempty(bestFeasibleAreas)
    result.bestFeasibleReport=truss_evaluate(model,bestFeasibleAreas);
else
    result.bestFeasibleReport=[];
    warning('TFWO:NoFeasibleDesign','No verified feasible candidate was found. Do not report minimum penalized fitness as feasible weight.');
end

    function z=clamp(x)
        z=min(max(x,model.areaMin),model.areaMax);
    end
    function value=evaluate(x)
        r=truss_evaluate(model,x);
        feCount=feCount+1;
        value=r.fitness;
        if value<bestGlobalFitness
            bestGlobalFitness=value;
            bestGlobalAreas=r.areas;
        end
        if r.feasible && r.weight<bestFeasibleWeight
            bestFeasibleWeight=r.weight;
            bestFeasibleAreas=r.areas;
        end
    end
end
