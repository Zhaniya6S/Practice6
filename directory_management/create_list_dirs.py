import os

os.mkdir('new_folder')

os.makedirs('parent/child/grandchild')

os.mkdir('existing_folder')
os.mkdir('existing_folder/nested')

if not os.path.exists('conditional_folder'):
    os.mkdir('conditional_folder')

paths = ['folder1', 'folder2', 'folder3']
for path in paths:
    os.mkdir(path)

nested_paths = ['project/src', 'project/docs', 'project/tests']
for path in nested_paths:
    os.makedirs(path, exist_ok=True)

print(os.listdir('.'))