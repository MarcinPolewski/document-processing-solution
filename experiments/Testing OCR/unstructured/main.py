from unstructured.partition.auto import partition

print('running..')
elements = partition(filename='./image3.jpg')
print('\n\n'.join([str(el) for el in elements]))
