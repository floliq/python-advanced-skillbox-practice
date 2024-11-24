import random
import sqlite3
from lib2to3.pgen2.tokenize import group

from module_13_db2.homework.hw3.main import insert_query

delete_commands_query = "DELETE FROM 'uefa_commands'"
delete_groups_query = "DELETE FROM 'uefa_draw'"

insert_query = """
    INSERT INTO 'uefa_commands' (command_name, command_country, command_level) VALUES (?, ?, ?)
"""

insert_to_group_teams = """
    INSERT INTO 'uefa_draw' (command_number, group_number) VALUES (?, ?)
"""

TEAMS = (
    ('B.Dortmund', 'Germany', 1),
    ('Liverpool', 'England', 1),
    ('Inter', 'Italy', 1),
    ('PSG', 'France', 1),
    ('Manchester City', 'England', 1),
    ('Bayern', 'Germany', 1),
    ('Red Bull Leipzig', 'Germany', 1),
    ('Real Madrid', 'Spain', 1),
    ('Barcelona', 'Spain', 1),
    ('Bayer 04', 'Germany', 1),
    ('Athletic Madrid', 'Spain', 1),
    ('Atalanta', 'Italy', 1),
    ('Juventus', 'Italy', 1),
    ('Benfica', 'Portugal', 1),
    ('Arsenal', 'England', 1),
    ('Brugge', 'Belgium', 1),
    ('Shahtar Donetsk', 'Russia', 2),
    ('Milan', 'Italy', 2),
    ('Feyenoord', 'Netherlands', 2),
    ('Sporting', 'Portugal', 2),
    ('PSV', 'Netherlands', 2),
    ('Dinamo Zagred', 'Croatia', 2),
    ('Salzburg', 'Austria', 2),
    ('Lille', 'France', 2),
    ('Tsrvena Zvezda', 'Serbia', 2),
    ('Young Boys', 'Switzerland', 2),
    ('Celtic', 'Scotland', 2),
    ('Slovan Bratislava', 'Slovakia', 2),
    ('Monaco', 'France', 2),
    ('Sparta Prague', 'Czechia', 2),
    ('Aston Villa', 'England', 2),
    ('Bolognia', 'Italy', 2),
    ('Gerona', 'Italy', 2),
    ('Stutgrard', 'Germany', 2),
    ('Storm', 'Austria', 2),
    ('Brest', 'France', 2),
    ('Roma', 'Italy', 2),
    ('Manchester United', 'England', 2),
    ('Porto', 'Portugal', 2),
    ('Ajax', 'Netherlands', 2),
    ('Rangers', 'Scotland', 2),
    ('Eintahkt', 'Germany', 2),
    ('Lazio', 'Italy', 2),
    ('Totenham', 'England', 2),
    ('Slavia', 'Czechia', 2),
    ('Real Sosiedad', 'Spain', 2),
    ('AZ Alkmar', 'Netherlands', 2),
    ('Braga', 'Portugal', 2),
    ('Olympiakos', 'Greece', 3),
    ('Lion', 'France', 3),
    ('PAOK', 'Greece', 3),
    ('Fenerbahce', 'Turkey', 3),
    ('Maccabi Tel-Aviv', 'Israel', 3),
    ('Ferencvaros', 'Hungary', 3),
    ('Qarabah', 'Azerbaijan', 3),
    ('Galatasaray', 'Turkey', 3),
    ('Victoria Plzen', 'Chechia', 3),
    ('Bodo Glimt', 'Norway', 3),
    ('Union Berlin', 'Germany', 3),
    ('Dinamo Kiev', 'Ukraine', 3),
    ('Ludogorets', 'Bulgaria', 3),
    ('Midjylland', 'Denmark', 3),
    ('Malmo', 'Sweden', 3),
    ('Dinamo Minsk', 'Belarus', 3)
)


def generate_lists_of_commands(numbers: int):
    eligible_teams = [team for team in TEAMS if team[2] == 1]
    high_teams = random.sample(eligible_teams, min(numbers, len(eligible_teams)))
    eligible_teams = [team for team in TEAMS if team[2] == 2]
    mid_teams = random.sample(eligible_teams, min(numbers * 2, len(eligible_teams)))
    eligible_teams = [team for team in TEAMS if team[2] == 3]
    low_teams = random.sample(eligible_teams, min(numbers, len(eligible_teams)))
    return high_teams, mid_teams, low_teams


def generate_test_data(
        cursor: sqlite3.Cursor,
        number_of_groups: int
) -> None:
    high, mid, low = generate_lists_of_commands(number_of_groups)
    all_teams = high + mid + low
    cursor.executemany(insert_query, all_teams)
    print('Список команд сформирован')
    for i in range(1, number_of_groups + 1):
        first = high.pop(random.randint(0, len(high) - 1))
        second = mid.pop(random.randint(0, len(mid) - 1))
        third = mid.pop(random.randint(0, len(mid) - 1))
        fourth = low.pop(random.randint(0, len(low) - 1))
        data = (
            (all_teams.index(first) + 1, i),
            (all_teams.index(second) + 1, i),
            (all_teams.index(third) + 1, i),
            (all_teams.index(fourth) + 1, i)
        )
        cursor.executemany(insert_to_group_teams, data)
    print('Группы сформированы')



if __name__ == '__main__':
    number_of_groups: int = int(input('Введите количество групп (от 4 до 16): '))
    with sqlite3.connect('../homework.db') as conn:
        cursor: sqlite3.Cursor = conn.cursor()
        cursor.execute(delete_commands_query)
        cursor.execute(delete_groups_query)
        generate_test_data(cursor, number_of_groups)
        conn.commit()
