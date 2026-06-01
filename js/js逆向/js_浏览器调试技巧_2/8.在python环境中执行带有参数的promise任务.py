import subprocess


result = subprocess.run(['node', 'attr_task_promise.js', '11', '22'], capture_output=True, text=True, encoding='utf-8')

print(result.stdout)