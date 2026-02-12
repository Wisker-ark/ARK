import webbrowser
import time

def validator(func):
    def wrapper(url):
        start_time = time.time()
        result = func(url)
        end_time = time.time()
        print(f'Время выполнения: {end_time - start_time:.2f} секунд')
        return result
    return wrapper

@validator
def open_url(url):
    webbrowser.open(url)
    return url


open_url("http://google.com")
