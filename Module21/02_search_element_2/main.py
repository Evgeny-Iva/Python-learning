# TODO здесь писать код
site = {
	'html': {
		'head': {
			'title': 'Мой сайт'
		},
		'body': {
			'h2': 'Здесь будет мой заголовок',
			'div': 'Тут, наверное, какой-то блок',
			'p': 'А вот здесь новый абзац'
		}
	}
}


def key_search(site, search, depth=None, current_depth=0):
	result = None
	if depth is not None and current_depth > depth:
		return result

	if search in site:
		return site[search]

	for key, value in site.items():
		if isinstance(value, dict):
			result = key_search(value, search, depth, current_depth + 1)
			if result:
				return result
	return result


def menu(site):
	search = input('Введите искомый ключ: ')
	depth_selection = input('Хотите ввести максимальную глубину? Y/N: ')
	if depth_selection.title() == 'Y':
		num = int(input('Введите максимальную глубину: '))
		return key_search(site, search, depth=num)
	else:
		return key_search(site, search)

print(menu(site))