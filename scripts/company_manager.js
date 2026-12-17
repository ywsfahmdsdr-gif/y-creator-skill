/**
 * Zero-dependency JS/Browser helper for y-creator-skill (v2.1 Meta-Agent Factory + CEO Profile).
 */

export function createIsolatedCompanyId() {
  return 'proj-' + Math.random().toString(16).slice(2, 10);
}

export function mergeUserProfile(profile = {}, updates = {}) {
  const uniq = (arr = [], add = []) => [...new Set([...arr, ...add].map((s) => String(s).trim()).filter(Boolean))];
  return {
    ceo_name: updates.ceo_name || profile.ceo_name || '',
    communication_style: updates.communication_style || profile.communication_style || '',
    personality_traits: uniq(profile.personality_traits, updates.personality_traits || []),
    likes: uniq(profile.likes, updates.likes || []),
    dislikes: uniq(profile.dislikes, updates.dislikes || []),
    ui_preferences: uniq(profile.ui_preferences, updates.ui_preferences || []),
    project_learnings_summary: uniq(profile.project_learnings_summary, updates.project_learnings_summary || []),
    updated_at: new Date().toISOString(),
  };
}

export function buildAgentSpec({ id, role, dept = 'general', budget = 100000, heartbeat = 60 }) {
  return {
    id,
    tier: 2,
    role,
    dept,
    monthly_token_budget: budget,
    tokens_used: 0,
    heartbeat_seconds: heartbeat,
  };
}

export function checkoutTicket(ticketsState, ticketId, agentId) {
  const tickets = [...(ticketsState.tickets || [])];
  const idx = tickets.findIndex((t) => t.id === ticketId);
  if (idx < 0) return { ok: false, error: `Ticket ${ticketId} not found` };
  const t = tickets[idx];
  if (t.lock_owner && t.lock_owner !== agentId) {
    return { ok: false, error: `Ticket locked by ${t.lock_owner}` };
  }
  tickets[idx] = {
    ...t,
    lock_owner: agentId,
    status: 'in_progress',
    updated_at: new Date().toISOString(),
  };
  return { ok: true, state: { tickets } };
}

export function postFeed(feedState, agentId, note, browsingUrl = '') {
  const feed = [...(feedState.feed || [])];
  feed.push({ ts: new Date().toISOString(), agent: agentId, note, browsing_url: browsingUrl });
  return { feed };
}

export function isDomainAllowed(url, sandboxPolicy) {
  try {
    const host = new URL(url).hostname.toLowerCase();
    const blocked = (sandboxPolicy.blocked_domains || []).map((d) => d.toLowerCase());
    if (blocked.some((d) => host === d || host.endsWith('.' + d))) return false;
    const allowed = (sandboxPolicy.allowed_domains || []).map((d) => d.toLowerCase());
    return !allowed.length || allowed.some((d) => host === d || host.endsWith('.' + d));
  } catch {
    return false;
  }
}

export function checkBudget(agent) {
  const limit = Number(agent.monthly_token_budget || 0);
  const used = Number(agent.tokens_used || 0);
  if (limit <= 0) return { allowed: true, pct: 0, warning: false };
  const pct = (used / limit) * 100;
  return {
    allowed: pct < 100,
    pct: Math.round(pct * 10) / 10,
    warning: pct >= 80 && pct < 100,
  };
}

export function queueApproval(approvalsState, id, action, agentId) {
  const approvals = [...(approvalsState.approvals || [])];
  approvals.push({
    id,
    action,
    requested_by: agentId,
    status: 'pending',
    created_at: new Date().toISOString(),
  });
  return { approvals };
}

export function exportBoardHtml(bundle, boardTemplateHtml) {
  const safeJson = JSON.stringify(bundle).replace(/<\//g, '<\\/');
  return String(boardTemplateHtml).replace('/*__COMPANY_DATA_PLACEHOLDER__*/null', safeJson);
}
