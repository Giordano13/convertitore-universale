"""Interface language: Italian (original texts) or English.

The language comes from CONVERTITORE_LANG, then from the saved setting, then
from the system: Italian on Italian systems, English everywhere else.
Windows are translated when they are shown; texts that change while the app
runs go through tr().
"""
import os
import re
from PyQt6.QtCore import QEvent, QLocale, QObject, QSettings
from PyQt6.QtWidgets import (QAbstractButton, QComboBox, QDoubleSpinBox, QGroupBox, QLabel,
    QLineEdit, QMessageBox, QSpinBox, QTableWidget, QTabWidget, QWidget, QApplication)

LANGUAGES = (('auto', 'Automatica (sistema)'), ('it', 'Italiano'), ('en', 'English'))
_language = None
_patterns = None


def settings():
    return QSettings('Giordano', 'ConvertitoreUniversale')


def language():
    global _language
    if _language is None:
        choice = os.environ.get('CONVERTITORE_LANG') or settings().value('language', 'auto')
        if choice not in ('it', 'en'):
            choice = 'it' if QLocale.system().language() == QLocale.Language.Italian else 'en'
        _language = choice
    return _language


def set_language(code):
    """Save the choice; it applies at the next start."""
    settings().setValue('language', code if code in ('auto', 'it', 'en') else 'auto')


def _compiled():
    global _patterns
    if _patterns is None:
        from translations_en import EN
        _patterns = []
        for key, value in EN.items():
            if '{}' in key or '{#}' in key:
                pieces = re.split(r'(\{\}|\{#\})', key)
                regex = '^' + ''.join('(.+?)' if piece == '{}' else r'(\d+)' if piece == '{#}' else re.escape(piece)
                                      for piece in pieces) + '$'
                _patterns.append((re.compile(regex, re.S), value))
        _patterns.sort(key=lambda item: -len(item[0].pattern))
    return _patterns


_english_values = None


def _english(text, depth=0):
    global _english_values
    from translations_en import EN
    if text in EN:
        return EN[text]
    if _english_values is None:
        _english_values = set(EN.values())
    if text in _english_values:
        return text  # already translated: keeps translate_tree idempotent
    stripped = text.strip()
    if stripped and stripped != text and stripped in EN:
        return text.replace(stripped, EN[stripped])
    if depth > 2:
        return text
    for regex, template in _compiled():
        match = regex.match(text)
        if match:
            parts = [_english(group, depth + 1) for group in match.groups()]
            result = template.replace('{}', '\x00').split('\x00')
            out = result[0] + ''.join(p + r for p, r in zip(parts, result[1:]))
            return re.sub(r'(?<![\d.])1 files\b', '1 file', out)
    if '\n' in text:
        return '\n'.join(_english(line, depth + 1) for line in text.split('\n'))
    if ': ' in text:
        head, tail = text.split(': ', 1)
        if head in EN or tail in EN:
            return _english(head, depth + 1) + ': ' + _english(tail, depth + 1)
    return text


def tr(text):
    if not isinstance(text, str) or not text or language() == 'it':
        return text
    return _english(text)


def translate_widget(widget):
    """Translate one widget's own visible texts in place (idempotent)."""
    if widget.property('i18n_skip'):
        return
    if widget.isWindow() and widget.windowTitle():
        widget.setWindowTitle(tr(widget.windowTitle()))
    if widget.toolTip():
        widget.setToolTip(tr(widget.toolTip()))
    if widget.accessibleName():
        widget.setAccessibleName(tr(widget.accessibleName()))
    if isinstance(widget, QMessageBox):
        widget.setText(tr(widget.text()))
        if widget.informativeText():
            widget.setInformativeText(tr(widget.informativeText()))
    elif isinstance(widget, QLabel):
        if widget.text():
            widget.setText(tr(widget.text()))
    elif isinstance(widget, QAbstractButton):
        if widget.text():
            widget.setText(tr(widget.text()))
    elif isinstance(widget, QLineEdit):
        if widget.placeholderText():
            widget.setPlaceholderText(tr(widget.placeholderText()))
    elif isinstance(widget, QComboBox):
        for index in range(widget.count()):
            widget.setItemText(index, tr(widget.itemText(index)))
    elif isinstance(widget, (QSpinBox, QDoubleSpinBox)):
        if widget.specialValueText():
            widget.setSpecialValueText(tr(widget.specialValueText()))
        if widget.prefix():
            widget.setPrefix(tr(widget.prefix()))
    elif isinstance(widget, QGroupBox):
        widget.setTitle(tr(widget.title()))
    elif isinstance(widget, QTabWidget):
        for index in range(widget.count()):
            widget.setTabText(index, tr(widget.tabText(index)))
    elif isinstance(widget, QTableWidget):
        for column in range(widget.columnCount()):
            item = widget.horizontalHeaderItem(column)
            if item is not None:
                item.setText(tr(item.text()))


def translate_tree(root):
    if language() == 'it':
        return
    translate_widget(root)
    for child in root.findChildren(QWidget):
        translate_widget(child)


class _ShowTranslator(QObject):
    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.Show and isinstance(obj, QWidget) and obj.isWindow():
            translate_tree(obj)
        return False


def install(app=None):
    """Translate every window (dialogs and message boxes too) when it opens."""
    app = app or QApplication.instance()
    if language() == 'it' or app is None or getattr(app, '_i18n_filter', None):
        return
    app._i18n_filter = _ShowTranslator(app)
    app.installEventFilter(app._i18n_filter)
