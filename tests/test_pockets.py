"""Наружные размеры ПЭТ и настройки ширины полос."""


def test_pet(app):
    assert app.js("""[[297,420],[420,297],[210,297],[297,210],[148,210],[210,148],
      [105,148],[148,105]].map(([a,b]) => {const g=pocketOuter(a,b); return [g.w,g.h]})""") == [
        [312,430],[435,305],[225,305],[312,220],[165,220],[225,155],[120,156],[164,114]]
    assert app.js("""(() => {
      const p = makePocket(); delete p.standard; delete p.ownTape;
      p.tape = 10;
      const old = normalize({objects:[base(),p]}).objects[1];
      return [old.w,old.h,old.ownTape];
    })()""") == [234,311,True]
    assert app.js("""(() => {
      const layout = wizLayout(910,305,{...wiz,fmt:systemName,header:false,margin:0,gx:0});
      const o = {...makePocket(),system:true};
      return [layout.C,layout.R,tapedLen(o,6),pocketMarkup(o,true).includes('translate(230 0)')];
    })()""") == [2,1,1646,True]


def test_widths(app):
    app.template()
    assert app.js("""(() => {
      const p = doc.objects.find(x=>x.type==='pocket');
      function change(sections,label,num) {
        const field = sections.flat().flatMap(s=>s ? [...s.querySelectorAll('label.nf')] : [])
          .find(n=>n.querySelector('b').textContent===label).querySelector('input');
        field.value=num; field.dispatchEvent(new Event('change'));
      }
      change(buildPocket(p),'Ширина самоклейки',11);
      change(buildBase(base()),'Скотч',5);
      change(buildBase(base()),'Самоклейка',9);
      const [a,b] = normalize(JSON.parse(JSON.stringify(doc))).objects.filter(x=>x.type==='pocket');
      const c = makePocket();
      return [a.tape,a.filmW,a.w,a.h,b.tape,b.filmW,c.tape,c.filmW];
    })()""") == [5,11,225,305,5,9,5,9]
