import time
from bot import App
import asyncio
from pdf import extrair_numeros_de_pdf

if __name__ == '__main__':
    base_url = 'https://newbets.com.br/loterias'
    player_name = 'Felix jr'
    value = 10
    date = "1: Object"
    numeros_por_palpite = 15
    palpites = extrair_numeros_de_pdf(
        "1.pdf", numeros_por_palpite=numeros_por_palpite)
    print(f"{len(palpites)} palpites de {numeros_por_palpite} dezenas encontrados")
    bot = App(base_url=base_url)

    bot.wait_for_loading()
    bot.start()
    for indice, palpite in enumerate(palpites, start=1):
        print(f"Palpite n° {palpites.index(palpite) + 1}")
        print(palpite)
        print("----" * 30)
        time.sleep(2)
        bot.amount_of_numbers(option=str(len(palpite)))
        bot.draw_date(date=date)
        bot.bet_value(value=value)
        bot.bet(palpite=palpite)
        bot.end_the_bet()

    # bot.put_the_player_name(player_name=player_name)
    # bot.end()
    # bot.get_code()
    print("Fim")
