import subprocess

def test_main_output():
    result = subprocess.run(['python', 'src/main.py'], capture_output=True, text=True)
    assert 'Hello from test_Project' in result.stdout
