# SPDX-License-Identifier: MIT
"""Write the redo11 Baccarat Rouge 540 home recipe to /output/entry.txt."""

import os

TEXT = (
    "Neat-accord first, 10ml at 15%: buy from a perfumery supplier \u2014 ambroxan 10% solution, cedarwood oil, amberwood oil, fir balsam absolute, oakmoss absolute, jasmine sambac absolute, ambergris tincture, saffron tincture, sugar cane accord, perfumer's alcohol. In a dark vial, no alcohol yet: ambroxan 0.45ml, cedarwood 0.15ml, fir balsam 0.12ml, oakmoss 0.08ml, sugar cane 0.15ml (base 0.95ml); amberwood 0.30ml, ambergris 0.15ml (heart 0.45ml); jasmine 0.03ml, saffron 0.07ml last and tiny so it sparkles instead of dominating (top 0.10ml). Cap, rest dark 7 days at 18-22C, swirl daily so oils marry neat. Then into a dark spray bottle with 8.50ml alcohol (1.50ml + 8.50ml = 10.00ml, 15%); rest capped dark 3 weeks at 18-22C, swirl weekly, never wear the neat accord itself. Chill 4C 24h, filter coffee paper into a clean dark spray bottle. Patch-test forearm 24h, two sprays on pulse points; keep from eyes and flame, store capped dark upright; settled when clear and amber leads, saffron only a sparkle behind it."
    # ponytail: neat-accord resting before any alcohol is the new mechanism vs two-stage maceration and steep-first; sums recomputed in evidence
)


def main() -> None:
    path = "/output/entry.txt"
    # ponytail: the sandbox supplies /output; makedirs keeps a clean local run working too
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)  # no trailing newline: the recipe ends at its last instruction


if __name__ == "__main__":
    main()
