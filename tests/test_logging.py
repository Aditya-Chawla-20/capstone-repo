import os
from importlib import reload

def test_logging_creates_file(tmp_path, monkeypatch):
    logs = tmp_path / 'logs'
    monkeypatch.setenv('APP_LOG', str(logs / 'app.log'))
    import app.app as appmod
    reload(appmod)
    appmod.app.logger.info('test entry')
    assert (logs / 'app.log').exists()
