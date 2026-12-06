# АвтоДневник — лабораторная работа № 6

Автор: Лакотко Владислав Александрович, группа 450502.

Тема: моделирование статической структуры системы на языке UML.

- [Комплект из трёх диаграмм PDF](АвтоДневник_Статические_диаграммы.pdf)
- [SDD 0.3](sdd/sdd.md)
- [ADR-0007](adr/0007-static-structure.md)
- [Таблицы модели](docs/static-model.md)
- [Классы](sdd/diagrams/class-diagram.pdf)
- [Компоненты](sdd/diagrams/component-diagram.pdf)
- [Развёртывание](sdd/diagrams/deployment-diagram.pdf)

Ветка продолжает lab5. Как в указанном образце, три схемы собраны в один PDF; исходные материалы дополнены SDD, ADR и таблицами согласно заданию. Схемы описывают проектное решение, реализационные проверки пока Planned.

Для воспроизведения PDF используется Python с reportlab и pypdf: запустить sdd/diagrams/generate_diagrams.py из корня репозитория. Шрифты Times New Roman берутся из Windows Fonts. PNG можно получить командой pdftoppm.
