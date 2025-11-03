from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    'grechka': {
        'гречка, г': 100,
        'вода, мл': 200,
        'соль, ч.л.': 0.5,
        'масло сливочное, г': 10,
    },
    'ovsyano-blin': {
        'овсяные хлопья, г': 30,
        'яйцо, шт': 1,
        'молоко, мл': 30,
        'соль, щепотка': 1,
    },
    'syrniki': {
        'творог, г': 200,
        'яйцо, шт': 1,
        'мука, г': 30,
        'сахар, ст.л.': 1,
        'соль, щепотка': 1,
    },
    'salad': {
        'помидор, шт': 1,
        'огурец, шт': 1,
        'лук репчатый, шт': 0.25,
        'масло растительное, ст.л.': 1,
        'соль, щепотка': 1,
    },
    'hot-sandwich': {
        'хлеб, ломтик': 1,
        'сыр, ломтик': 1,
        'колбаса, ломтик': 1,
        'кетчуп, ч.л.': 0.5,
    },
}


def recipe_view(request, dish):
    # Получаем рецепт для указанного блюда
    recipe = DATA.get(dish)

    if not recipe:
        # Если рецепт не найден, возвращаем пустой контекст
        context = {'recipe': {}}
        return render(request, 'calculator/index.html', context)

    # Создаем копию рецепта для изменения
    adjusted_recipe = recipe.copy()

    # Получаем количество порций из параметра запроса
    servings = request.GET.get('servings')

    if servings:
        try:
            servings = int(servings)
            if servings > 0:
                # Умножаем количество каждого ингредиента на количество порций
                for ingredient, quantity in adjusted_recipe.items():
                    adjusted_recipe[ingredient] = quantity * servings
        except (ValueError, TypeError):
            # Если servings не число, используем рецепт без изменений
            pass

    context = {
        'recipe': adjusted_recipe
    }

    return render(request, 'calculator/index.html', context)