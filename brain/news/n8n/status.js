const S = $getWorkflowStaticData('global');
const items = Object.entries(S.items || {}).slice(-30).map(([id, v]) => ({ id, ...v }));
return [{ json: { lastRun: S.lastRun || null, queueSize: S.queueSize || 0, token: S.token || null, items } }];
