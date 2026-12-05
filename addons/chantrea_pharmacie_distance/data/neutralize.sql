-- Copie neutralisée (odoo neutralize, scripts/restauration.sh) : elle ne relève plus le bot Telegram des
-- pharmacies, qui répondrait aux vrais patients depuis la copie (audit du lot 20).
DELETE FROM ir_config_parameter
 WHERE key IN ('chantrea_pharmacie_distance.telegram_jeton', 'chantrea_pharmacie_distance.telegram_decalage');
