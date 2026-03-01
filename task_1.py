import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    # 1. геттеры Печать названия товаров и их количество
    @property                   # геттер для свойства name_items
    def name_items(self):
        return self.__name_items

    @property                   # геттер для свойства number_items
    def number_items(self):
        return self.__number_items

    # 2. Добавь товар в чек Напиши метод add_item_to_cheque. Он добавляет товары в чек
    def add_item_to_cheque(self, name):
        # Проверка длины названия (0 или больше 40 символов)
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')

        # Проверка наличия в справочнике
        if name not in self.__item_price:  #  Проверка через self.__item_price
            raise NameError('Позиция отсутствует в товарном справочнике')

        # Добавляем товар и увеличиваем счётчик
        self.__name_items.append(name)  #  Через self
        self.__number_items += 1  #  Через self


#3. Удали товар из чека
    def delete_item_from_check(self, name):

        # Проверка наличия товара
        if name not in self.__name_items:  #  Проверка через self.__name_items
            raise NameError('Позиция отсутствует в чеке')

        # Убираем товар и уменьшаем счётчик
        self.__name_items.remove(name)  #  Через self
        self.__number_items -= 1  #  Через self

# 4. Посчитай общую стоимость товаров
    def check_amount(self):
        total = 0  # Сумма
        # Проходим по товарам в чеке и суммируем цены
        for name in self.__name_items:  # Берем товары из чека
            total += self.__item_price[name]  # Добавляем цену товара по ключу name

    # Проверка на скидку (больше 10 товаров)
        if self.__number_items > 10:
            total *= 0.9  # 10% скидка
        return total  # Возвращаем сумму

# 5. Вычисли НДС для товаров со ставкой 20%
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []  # Список товаров с 20% НДС
        total_tax20 = 0.0  # Общая сумма НДС
        # Проходим по товарам в чеке у которых 20% налог
        for name in self.__name_items:  # Берем товары из чека
            if self.__tax_rate.get(name) == 20:
                twenty_percent_tax.append(name)  # Добавляем товар в список
                total_tax20 += 0.2 * (self.__item_price.get(name, 0))  # Цена товара

    # Скидка на НДС, если товаров в чеке >10
        if self.__number_items > 10:
            total_tax20 *= 0.9  # -10%
        return total_tax20  # Возвращаем общую сумму НДС

# 6. Вычисли НДС для товаров со ставкой 10%
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []  # Список товаров с 10% НДС
        total_tax10 = 0.0  # Общая сумма НДС
        # Проходим по товарам в чеке у которых 10% налог
        for name in self.__name_items:  # Берем товары из чека
            if self.__tax_rate.get(name) == 10:
                ten_percent_tax.append(name)  # Добавляем товар в список
                total_tax10 += 0.1 * (self.__item_price.get(name, 0))  # Цена товара

    # Скидка на НДС, если товаров в чеке >10
        if self.__number_items > 10:
            total_tax10 *= 0.9  # -10%
        return total_tax10  # Возвращаем общую сумму НДС

# 7. Посчитай общую сумму налогов
    def total_tax(self):
        total_tax = self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
        return total_tax

# 8. Верни номер телефона покупателя Напиши статический метод
    @staticmethod
    def get_telephone_number(telephone_number):
    # Проверяем, что это не целое число
        if type(telephone_number) is not int:
            raise ValueError('Необходимо ввести цифры')

    # Проверяем длину (10 цифр)
        if len(str(telephone_number)) != 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
    # Возвращаем полный номер
        return f"+7{telephone_number}"

        # Проверка каждого пункта задания:
        # Проверка задания 2

register = OnlineSalesRegisterCollector()
register.add_item_to_cheque('чипсы')
print(register.name_items)      # ['чипсы']
print(register.number_items)    # 1
# Вызовет ValueError - аргумент больше 40 символов:
#register.add_item_to_cheque('ОченьДлинноеНазваниеТовараБольшеСорокаСимволов123456789')
# Вызовет NameError - пиццы в списке дефолтном нет:
#register.add_item_to_cheque('пицца')

        # Проверка задания 3
register.delete_item_from_check('чипсы')
print(register.name_items)      # ['кола']
print(register.number_items)    # 1

# NameError — товара нет в чеке
# register.delete_item_from_check('печенье')
# Вывод: NameError: Позиция отсутствует в чеке