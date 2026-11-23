function result = run_benchmark(which, userOptions)
%RUN_BENCHMARK Reproduce a TFWO search on one selected manuscript example.
% Examples:
%   run_benchmark('25');
%   run_benchmark('72',struct('seed',2,'maxIter',80));
%   run_benchmark('200',struct('seed',1,'verbose',false));
%   run_benchmark('10',struct('maxIter',150));
if nargin<2, userOptions=struct(); end
root=fileparts(mfilename('fullpath'));
addpath(fullfile(root,'src'),fullfile(root,'benchmarks'));
which=char(which);
switch which
    case '10'
        model=truss10(); defaults=struct('nWh',3,'nObW',10,'maxIter',150,'seed',1,'verbose',true);
    case '25'
        model=truss25(); defaults=struct('nWh',3,'nObW',10,'maxIter',100,'seed',1,'verbose',true);
    case '200'
        model=truss200(); defaults=struct('nWh',3,'nObW',20,'maxIter',180,'seed',1,'verbose',true);
    case '72'
        model=truss72(); defaults=struct('nWh',3,'nObW',10,'maxIter',80,'seed',1,'verbose',true);
    otherwise
        error('Unsupported benchmark. Use 10, 25, 200, or 72 only.');
end
names=fieldnames(userOptions);
for i=1:numel(names)
    defaults.(names{i})=userOptions.(names{i});
end
result=tfwo_optimize(model,defaults);
if ~isempty(result.bestFeasibleReport)
    truss_print_report(model,result.bestFeasibleReport);
else
    fprintf('Only penalized (possibly infeasible) candidate available:\n');
    truss_print_report(model,result.bestPenalizedReport);
end
out=fullfile(root,'results','generated');
if ~exist(out,'dir'), mkdir(out); end
save(fullfile(out,sprintf('truss%s_seed%d.mat',which,defaults.seed)),'result','defaults');
csvwrite(fullfile(out,sprintf('truss%s_seed%d_history.csv',which,defaults.seed)),result.history);
if ~isempty(result.bestFeasibleAreas)
    csvwrite(fullfile(out,sprintf('truss%s_seed%d_areas.csv',which,defaults.seed)),result.bestFeasibleAreas);
end
end
