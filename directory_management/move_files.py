import os
import shutil

shutil.move('source.txt', 'destination.txt')

shutil.move('docs/report.txt', 'archive/report.txt')

os.rename('old_name.txt', 'new_name.txt')

shutil.move('data/file.txt', 'backups/file.txt')

source_folder = 'documents'
destination_folder = 'archive/documents'
shutil.move(source_folder, destination_folder)

file_moves = [
    ('file1.txt', 'folder1/file1.txt'),
    ('file2.txt', 'folder1/file2.txt'),
    ('file3.txt', 'folder2/file3.txt')
]

for src, dst in file_moves:
    if os.path.exists(src):
        shutil.move(src, dst)