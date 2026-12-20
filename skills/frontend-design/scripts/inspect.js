(() => {
  const uppercase = new Set();
  const gradients = new Set();
  const colors = new Map();

  function selector(element) {
    if (element.id) {
      return '#' + CSS.escape(element.id);
    }

    const parent = element.parentElement;

    if (!parent) {
      return element.localName;
    }

    const position = Array.prototype.indexOf.call(parent.children, element) + 1;

    return selector(parent) + ' > ' + element.localName + ':nth-child(' + position + ')';
  }

  function recordColor(color, role, locate) {
    if (!color || color === 'rgba(0, 0, 0, 0)' || color === 'transparent') {
      return;
    }

    if (!colors.has(color)) {
      colors.set(color, { color, example: locate(), roles: new Set() });
    }

    colors.get(color).roles.add(role);
  }

  function rendersAsCaps(style, text) {
    if (text.toUpperCase() === text.toLowerCase()) {
      return false;
    }

    if (style.textTransform.includes('uppercase') || style.fontVariantCaps.includes('small-caps')) {
      return true;
    }

    return style.textTransform === 'none' && text === text.toUpperCase();
  }

  function inspectStyles(style, text, locate) {
    const images = [style.backgroundImage, style.borderImageSource, style.maskImage];

    if (images.some(image => /(?:linear|radial|conic)-gradient\(/i.test(image))) {
      gradients.add(locate());
    }

    if (text) {
      if (rendersAsCaps(style, text)) {
        uppercase.add(locate());
      }

      recordColor(style.color, 'text', locate);
    }

    recordColor(style.backgroundColor, 'surface', locate);

    for (const side of ['Top', 'Right', 'Bottom', 'Left']) {
      if (parseFloat(style['border' + side + 'Width']) > 0) {
        recordColor(style['border' + side + 'Color'], 'border', locate);
      }
    }
  }

  for (const element of document.querySelectorAll('*')) {
    if (!element.checkVisibility({ opacityProperty: true, visibilityProperty: true })) {
      continue;
    }

    const text = Array.from(element.childNodes)
      .filter(node => node.nodeType === Node.TEXT_NODE)
      .map(node => node.textContent)
      .join('').trim();

    inspectStyles(getComputedStyle(element), text, () => selector(element));

    for (const pseudo of ['::before', '::after']) {
      const style = getComputedStyle(element, pseudo);
      const hidden = style.display === 'none' || style.visibility === 'hidden' || style.opacity === '0';

      if (hidden || ['none', 'normal'].includes(style.content)) {
        continue;
      }

      inspectStyles(style, style.content.replace(/^"|"$/g, ''), () => selector(element) + pseudo);
    }
  }

  return {
    uppercase: [...uppercase],
    gradients: [...gradients],
    colors: Array.from(colors.values(), ({ color, example, roles }) => ({
      color,
      example,
      roles: [...roles],
    })),
  };
})();
