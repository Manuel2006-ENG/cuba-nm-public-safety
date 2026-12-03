 **VCRC&#xA0;**

%% Violent Crime Rate Comparison 

categories = categorical({'Cuba, NM','New Mexico','United States'}); 

categories = reordercats(categories, {'Cuba, NM','New Mexico','United States'}); 

values = [927, 717, 359]; 

figure('Color', [0.97 0.95 0.93]); 

b = bar(categories, values, 0.55); 

b.FaceColor = 'flat'; 

b.CData = [0.78 0.25 0.17; 0.14 0.23 0.33; 0.18 0.42 0.31]; 

ylabel('Violent Crime Rate (per 100,000 residents)'); 

title('Violent Crime Rate Comparison'); 

ylim([0 1100]); 

grid on; box off; 

for i = 1:length(values) 

text(i, values(i)+30, num2str(values(i)), ... 

'HorizontalAlignment', 'center', 'FontWeight', 'bold'); 

end 

**CRRTNA&#xA0;**

%% Chart 2 - Crime Rates Relative to National Average 

labels = {'Total Crime vs National', 'Violent Crime vs National', 'Property Crime vs National'}; 

pct_above = [112, 158, 102]; 

figure('Color', [0.97 0.95 0.93]); 

b = barh(categorical(labels), pct_above, 0.55); 

b.FaceColor = 'flat'; 

b.CData = [0.78 0.25 0.17; 0.78 0.25 0.17; 0.83 0.63 0.09]; 

xlabel('Percent Higher than National Average'); 

title('Cuba, NM Crime Rates Relative to U.S. Average'); 

xlim([0 200]); 

grid on; box off; 

for i = 1:length(pct_above) 

text(pct_above(i)+5, i, sprintf('+%d%%', pct_above(i)), ... 

'VerticalAlignment', 'middle', 'FontWeight', 'bold'); 

end 

**PP&#xA0;**

%% Chart 3 - Population Profile 

figure('Color', [0.97 0.95 0.93], 'Position', [100 100 1000 420]); 

subplot(1,3,1); 

bar(1, 462, 0.45, 'FaceColor', [0.14 0.23 0.33]); 

set(gca, 'XTick', 1, 'XTickLabel', {'Cuba'}); 

title('Population'); 

ylabel('Residents'); 

ylim([0 600]); 

text(1, 490, '462', 'HorizontalAlignment', 'center', 'FontWeight', 'bold'); 

box off; grid on; 

subplot(1,3,2); 

bar(1:3, [33.6 39.4 38.9], 0.55, 'FaceColor', 'flat', ... 

'CData', [0.78 0.25 0.17; 0.14 0.23 0.33; 0.18 0.42 0.31]); 

set(gca, 'XTick', 1:3, 'XTickLabel', {'Cuba', 'New Mexico', 'U.S.'}); 

title('Median Age'); 

ylabel('Years'); 

ylim([0 50]); 

text(1:3, [33.6 39.4 38.9]+1.8, {'33.6','39.4','38.9'}, ... 

'HorizontalAlignment', 'center', 'FontWeight', 'bold'); 

box off; grid on; 

subplot(1,3,3); 

bar(1:3, [22.5 17.8 12.5], 0.55, 'FaceColor', 'flat', ... 

'CData', [0.78 0.25 0.17; 0.14 0.23 0.33; 0.18 0.42 0.31]); 

set(gca, 'XTick', 1:3, 'XTickLabel', {'Cuba', 'New Mexico', 'U.S.'}); 

title('Poverty Rate'); 

ylabel('Percent'); 

ylim([0 30]); 

text(1:3, [22.5 17.8 12.5]+0.9, {'22.5%','17.8%','12.5%'}, ... 

'HorizontalAlignment', 'center', 'FontWeight', 'bold'); 

box off; grid on; 

sgtitle('Population Profile - Cuba, NM (ACS Estimates)'); 

**PSR&#xA0;**

%% Chart 4 - Police Staffing Ratio 

categories = categorical({'Cuba, NM', 'New Mexico Average', 'U.S. Average'}); 

categories = reordercats(categories, {'Cuba, NM', 'New Mexico Average', 'U.S. Average'}); 

values = [8.0, 4.4, 3.3]; 

figure('Color', [0.97 0.95 0.93]); 

b = bar(categories, values, 0.5); 

b.FaceColor = 'flat'; 

b.CData = [0.78 0.25 0.17; 0.14 0.23 0.33; 0.18 0.42 0.31]; 

ylabel('Law Enforcement Employees per 1,000 Residents'); 

title('Police Staffing Ratio Comparison'); 

ylim([0 10]); 

grid on; box off; 

for i = 1:length(values) 

text(i, values(i)+0.3, num2str(values(i)), ... 

'HorizontalAlignment', 'center', 'FontWeight', 'bold'); 

end 

**PRS&#xA0;**

%% Chart 5 - Project Results Summary 

categories = categorical({'Crime Sources', 'Population Metrics', 'Charts Generated', 'Solutions Proposed', 'Research Pillars'}); 

categories = reordercats(categories, {'Crime Sources', 'Population Metrics', 'Charts Generated', 'Solutions Proposed', 'Research Pillars'}); 

values = [3, 4, 5, 5, 3]; 

figure('Color', [0.97 0.95 0.93]); 

b = bar(categories, values, 0.6); 

b.FaceColor = 'flat'; 

b.CData = [0.78 0.25 0.17; 0.14 0.23 0.33; 0.83 0.63 0.09; 0.18 0.42 0.31; 0.10 0.14 0.20]; 

ylabel('Count'); 

title('Project Results and Deliverables Summary'); 

ylim([0 7]); 

grid on; box off; 

for i = 1:length(values) 

text(i, values(i)+0.25, num2str(values(i)), ... 

'HorizontalAlignment', 'center', 'FontWeight', 'bold'); 

end 

**SPR&#xA0;**

%% Chart 6 - Solution Priority Ranking 

solutions = {'Place-based prevention'; 'PD-Court information flow'; ... 

'Community violence interruption'; 'Public safety dashboard'; ... 

'Sustain community contact'}; 

priority = [5, 4, 4, 3, 5]; 

figure('Color', [0.97 0.95 0.93]); 

b = barh(1:5, priority, 0.55); 

b.FaceColor = 'flat'; 

b.CData = [0.78 0.25 0.17; 0.14 0.23 0.33; 0.18 0.42 0.31; 0.83 0.63 0.09; 0.78 0.25 0.17]; 

set(gca, 'YTick', 1:5, 'YTickLabel', solutions, 'YDir', 'reverse'); 

xlabel('Priority / Feasibility Score (1-5)'); 

title('Recommended Solutions - Priority Ranking'); 

xlim([0 6]); 

grid on; box off; 

for i = 1:length(priority) 

text(priority(i)+0.15, i, num2str(priority(i)), ... 

'VerticalAlignment', 'middle', 'FontWeight', 'bold'); 

end
