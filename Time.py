class Time:
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds
        self._normalize_time()

    def _normalize_time(self):
        """Приводит время к корректному формату (секунды < 60, минуты < 60)"""
        # Обрабатываем секунды
        if self.seconds >= 60:
            self.minutes += self.seconds // 60
            self.seconds = self.seconds % 60
        elif self.seconds < 0:
            # Если секунды отрицательные, занимаем у минут
            borrow_minutes = (-self.seconds) // 60 + 1
            self.minutes -= borrow_minutes
            self.seconds += borrow_minutes * 60

        # Обрабатываем минуты
        if self.minutes >= 60:
            self.hours += self.minutes // 60
            self.minutes = self.minutes % 60
        elif self.minutes < 0:
            # Если минуты отрицательные, занимаем у часов
            borrow_hours = (-self.minutes) // 60 + 1
            self.hours -= borrow_hours
            self.minutes += borrow_hours * 60

        # Обрабатываем часы (если больше 24, то циклически)
        if self.hours >= 24:
            self.hours = self.hours % 24
        elif self.hours < 0:
            self.hours = 24 - (-self.hours) % 24

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

    def add_time(self, seconds_to_add):
        """Добавляет заданное количество секунд ко времени"""
        self.seconds += seconds_to_add
        self._normalize_time()

    def __eq__(self, other):
        """Проверяет равенство двух объектов времени"""
        if not isinstance(other, Time):
            return False
        return (self.hours == other.hours and
                self.minutes == other.minutes and
                self.seconds == other.seconds)