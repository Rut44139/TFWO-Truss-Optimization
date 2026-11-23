function run_tests()
%RUN_TESTS Basic model, FE, and manuscript-design regression checks.
root=fileparts(mfilename('fullpath'));
addpath(fullfile(root,'tests'));
test_fem_analytic();
test_models();
check_manuscript_designs();
test_reference_results();
end
