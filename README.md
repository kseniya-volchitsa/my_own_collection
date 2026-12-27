# Домашнее задание к занятию 6 «Создание собственных модулей»

Студент: Ксения Волчица
Дата выполнения: 27.12.2026

## Что сделано

Написан собственный модуль `my_own_module`, который создаёт текстовый файл на удалённом хосте по пути `path` с содержимым `content`. Модуль поддерживает check mode, идемпотентен (не перезаписывает файл, если содержимое совпадает). Модуль и роль `my_own_role` собраны в collection `my_own_namespace.yandex_cloud_elk`, collection собрана в `.tar.gz` и установлена из архива. Playbook `test_role.yml` использует роль из установленной collection.

## Структура

```
08-ansible-06-module/
├── my_own_module/
│   ├── my_own_module.py       # модуль
│   └── playbook.yml           # single task playbook
├── my_own_namespace/
│   └── yandex_cloud_elk/      # collection
│       ├── galaxy.yml
│       ├── README.md
│       ├── meta/runtime.yml
│       ├── plugins/modules/my_own_module.py
│       ├── roles/my_own_role/
│       │   ├── defaults/main.yml
│       │   ├── tasks/main.yml
│       │   └── meta/main.yml
│       ├── playbooks/test_role.yml
│       └── my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
└── test-install/
    ├── my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
    └── test_role.yml
```

## Ход работы

### Модуль

- Создан `my_own_module.py` с `DOCUMENTATION`, `EXAMPLES`, `RETURN`.
- Параметры: `path` (обязательный), `content` (обязательный).
- Логика: создаёт родительский каталог, если его нет; если файл существует с тем же содержимым — `changed=False`; иначе пишет файл и `changed=True`.
- Поддерживает check mode (`supports_check_mode=True`).
- Локальная проверка: `ANSIBLE_LIBRARY=. ansible localhost -m my_own_module -a "path=/tmp/my_own_test.txt content='hello from my_own_module'"` — `CHANGED`, файл создан.
- Идемпотентность: `ansible-playbook playbook.yml` дважды — `changed=1`, затем `changed=0`.

### Collection

- `ansible-galaxy collection init my_own_namespace.yandex_cloud_elk`.
- Модуль перенесён в `plugins/modules/`.
- Создана роль `my_own_role` с `defaults/main.yml` (`path`, `content`), `tasks/main.yml` (использует `my_own_namespace.yandex_cloud_elk.my_own_module`), `meta/main.yml`.
- `galaxy.yml` заполнен: namespace, name, version 1.0.0, authors, description, repository.
- Закоммичено, тег `1.0.0`, запушено в GitHub: https://github.com/kseniya-volchitsa/my_own_collection
- Собран `.tar.gz`: `ansible-galaxy collection build`.

### Установка из архива и запуск

- `ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz` — установлено в `~/.ansible/collections/`.
- `ansible-galaxy collection list | grep my_own_namespace` — `my_own_namespace.yandex_cloud_elk 1.0.0`.
- `ansible-playbook test_role.yml` — роль из collection выполнилась, файл `/tmp/my_own_test.txt` содержит `hello from my_own_module`.

## Ссылки

- Репозиторий collection: https://github.com/kseniya-volchitsa/my_own_collection
- Архив collection: https://github.com/kseniya-volchitsa/my_own_collection/blob/main/my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz (если закоммичен) или приложен отдельно

## Скриншоты

- Скриншот 1: `01-ansible-env-setup.png` — окружение Ansible (ansible --version)
- Скриншот 2: `02-my-own-module.png` — my_own_module.py
- Скриншот 3: `03-module-local-run.png` — локальный запуск модуля
- Скриншот 4: `04-playbook-idempotence.png` — идемпотентность playbook
- Скриншот 5: `05-collection-init.png` — ansible-galaxy collection init
- Скриншот 6: `06-collection-structure.png` — структура collection
- Скриншот 7: `07-collection-tag.png` — git tag 1.0.0
- Скриншот 8: `08-collection-build.png` — ansible-galaxy collection build
- Скриншот 9: `09-collection-install.png` — установка из архива
- Скриншот 10: `10-playbook-run.png` — запуск playbook из collection
