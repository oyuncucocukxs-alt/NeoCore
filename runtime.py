import subprocess
import tempfile

def run_code(code: str):
    with tempfile.NamedTemporaryFile(mode='w+', suffix='.py') as f:
        f.write(code)
        f.flush()

        result = subprocess.run(
            ['python3', f.name],
            capture_output=True,
            text=True,
            timeout=2
        )

    return {
        'stdout': result.stdout,
        'stderr': result.stderr
    }
