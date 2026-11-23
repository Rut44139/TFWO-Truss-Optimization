function a = truss_project(model,x)
%TRUSS_PROJECT Clamp continuous variables or project to allowed discrete areas.
% Projection is performed BEFORE both FE analysis and fitness calculation.
a = min(max(x(:),model.areaMin),model.areaMax);
if ~isempty(model.allowedAreas)
    allowed = sort(model.allowedAreas(:));
    for j=1:numel(a)
        [~,i] = min(abs(allowed-a(j)));
        a(j) = allowed(i);
    end
end
end
