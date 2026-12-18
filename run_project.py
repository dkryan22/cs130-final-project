from pathlib import Path
import nbformat
from nbconvert.preprocessors import ExecutePreprocessor
for name in ['player_analysis.ipynb','team_analysis.ipynb']:
    path = Path(name)
    nb = nbformat.read(path, as_version=4)
    ExecutePreprocessor(timeout=300,kernel_name='python3').preprocess(nb, {'metadata':{'path':'.'}})
    nbformat.write(nb,path)
player = Path('player_results.txt').read_text()
team = Path('team_results.txt').read_text()
for name in ['README.md','article.md']:
    template = Path(name+'.template').read_text()
    Path(name).write_text(template.replace('PLAYER_RESULTS',player).replace('TEAM_RESULTS',team))
print('Finished. Review results and upload project files.')
