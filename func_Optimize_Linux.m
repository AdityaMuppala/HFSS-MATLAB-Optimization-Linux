function costFunc = func_Optimize(param_X)

Dummy = 0;
CylTable = table([Dummy,param_X]);
writetable(CylTable,'OptimValues.csv')

% Use -ng for no GUI. -RunScript does not exit after simulation, which is
% helpful for debugging but the optimization wont work because HFSS has to close for that. 
% Use -ng to make HFSS run without GUI which is much
% faster. Otherwise it will open and close an HFSS instance for each run.

% runPyCmd = '/tools/ansoft/AnsysEM/v241/Linux64/ansysedt -RunScript HFSS_Main_Linux.py';
runPyCmd = '/tools/ansoft/AnsysEM/v241/Linux64/ansysedt -RunScriptAndExit HFSS_Main_Linux.py';
% runPyCmd = '/tools/ansoft/AnsysEM/v241/Linux64/ansysedt -ng -RunScriptAndExit HFSS_Main_Linux.py';
[~,msg] = system(runPyCmd);

SData = readtable('Sparams.csv');
% figure(2)
% plot(SData{:,1},SData{:,2})

S11 = SData{:,2};
costFunc = max(S11(51:251)); % 51 to 251 is from 8.5 GHz to 10.5 GHz

T = [param_X,costFunc]
dlmwrite('Sim_History.csv',T,'delimiter',',','-append') %Saving a record of all results

end

