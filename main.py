#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Prints an original Unicode/ASCII artwork. Standard library only,
deterministic output.
"""

ART = r"""
   *      .        *         .        *        .-~~~-.    *
             /\              /\              /  _    \
            /  \            /  \            |  (__)   |
           / /\ \__________/ /\ \            \  ~~~  /
           \____/          \____/             '-...-'
          /                        \      o
         |    ^                ^    |         O
         |           _.._           |   ~  ~  ~
         |          / __ \          |  ~    ~     \   /
          \        ( (__) )        /  ~  ~  ~      \ /
           \        \_o_/~~~~~~~~~/  ~    ~     ~~~\/~~~
            \      __/   \__     / ~  ~  ~     / ~  @  (o) ~ \
             '-.__/         \__.-'   ~        /____________\
            .-==================-.     o      \____________/
           /   |   .--------.   |   \            \________/
          |____|   | o    [] |   |____|     O        o
               |   '--------'   |      *
               |     ______     |          .        *
              _|    |      |    |_
             (___)  |      |  (___)          *
                    '------'       .    *
   Mission control, send more broth: these noodles refuse to land.
"""


def main() -> None:
    print(ART.strip("\n"))


if __name__ == "__main__":
    main()
