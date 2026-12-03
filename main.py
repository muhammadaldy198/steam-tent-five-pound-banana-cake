import os
# Steam-tented two-texture five-pound banana cake, 990 characters.

ENTRY = """FIVE-POUND BANANA CAKE
1lb/454g each plain flour, soft butter, caster sugar, shelled eggs, very ripe banana flesh; 2tsp baking powder, 1tsp salt, 1tsp vanilla.
1 Heat 165C/330F. Line 23cm/9in loaf tin; set pan of boiling water below rack.
2 Mash 3/4 banana smooth; cut 1/4 into 1cm coins.
3 Beat butter+sugar 4min pale/fluffy; beat eggs in one by one (curdle? 1tbsp flour), vanilla, mash.
4 Fold flour+baking powder+salt, then coins, just combined. Level; shallow groove down centre.
5 Bake 70-80min: domed, mahogany edges, centre springs back, skewer moist crumbs. Tent foil last 20min if dark. Rest 15min, unmould, wrap warm: velvet crumb, jammy banana pockets, caramelised crust.
Variations: A Coconut-lime: 60g desiccated coconut+lime zest, glaze lime juice+icing sugar. B Espresso-cacao: 2tsp espresso+30g cocoa swirled in half batter.
Tips: Moist-steam+wrap warm traps steam. Rise-centre groove+shut door 45min stops crack/sink. Banana-black skins, mash coarse; aroma peaks overnight."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
