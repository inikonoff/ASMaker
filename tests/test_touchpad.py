"""Прокрутка над холстом меняет только положение вида и масштаб."""


def test_touchpad_and_mouse(app):
    app.template()
    assert app.js("""(async () => {
      const saved = JSON.stringify(doc);
      const wheel = opts => {
        const {x,y,z} = view;
        stage.dispatchEvent(new WheelEvent('wheel', {cancelable:true, ...opts}));
        return [view.x-x, view.y-y, view.z===z];
      };
      const result = [wheel({deltaY:12}), wheel({deltaX:-8,deltaY:19}),
        wheel({deltaX:7}), wheel({deltaY:100})];
      await new Promise(resolve => setTimeout(resolve, 200));
      result.push(wheel({deltaY:100}), wheel({deltaY:3,deltaMode:1}),
        wheel({deltaY:-5,ctrlKey:true}), wheel({deltaY:1,altKey:true}));
      return [result.slice(0,4),result.slice(4).map(r=>r[2]),saved===JSON.stringify(doc)];
    })()""") == [[[0,-12,True],[8,-19,True],[-7,0,True],[0,-100,True]], [False]*4, True]


def test_force_touchpad(app):
    app.js("""() => {
      const mode = document.querySelector('#scrollMode');
      mode.value = 'pad'; mode.dispatchEvent(new Event('change'));
    }""")
    app.page.reload()
    app.page.wait_for_selector('#scrollMode', state='attached')
    assert app.js("""(() => {
      const {y,z} = view;
      stage.dispatchEvent(new WheelEvent('wheel',{deltaY:3,deltaMode:1}));
      const moved = view.y === y-48 && z === view.z;
      stage.dispatchEvent(new WheelEvent('wheel',{deltaY:4,ctrlKey:true}));
      return moved && z !== view.z;
    })()""")
