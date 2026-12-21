"""Поздняя загрузка шрифтов не должна сдвигать сохранённые слои."""


def test_reopen_text_and_plate(app):
    app.template()
    positions = app.js("""async () => {
      addText(); addPlate();
      const layers = () => doc.objects.filter(o => o.type === 'text').slice(-2);
      const coords = () => layers().map(o => [o.x, o.y, o.w, o.h]);
      await Promise.all(layers().map(o => document.fonts.load(fontStr(o, 40), 'АаЯя Aa')));
      layers().forEach((o, i) => {
        o.rot = i * 90;
        o.align = 'center';
        syncDerived(o);
        o.x = 125 + i * 300; o.y = 90;
      });
      const result = [coords()];
      const original = textLayout;
      for (let i = 0; i < 4; i++) {
        const saved = JSON.parse(JSON.stringify(serialize(false)));
        // Воспроизводим другую ширину текста до загрузки шрифта независимо от кэша браузера.
        try {
          textLayout = o => { const l = original(o); return { ...l, w: l.w + 50 }; };
          applyData(saved);
        } finally { textLayout = original; }
        relayoutTexts();
        await new Promise(resolve => setTimeout(resolve, 100));
        result.push(coords());
      }
      return result;
    }""")
    assert len(positions[0]) == 2
    assert positions == [positions[0]] * 5
