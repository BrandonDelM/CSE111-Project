// Empty: requests go to the same server that served the page
const link = ''                     

export async function createEvents(event, club, location, date, start, end) {
  const response = await fetch(`${link}/api/create/events`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ event, club, location, date, start, end })
  });

  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const data = await response.json();
  return data
}

export async function addMembers(id, club) {
  const response = await fetch(`${link}/api/add/members`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id, club })
  });

  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const data = await response.json();
  return data
}

export async function addOfficer(id, position, club) {
  const response = await fetch(`${link}/api/update/officers`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id, position, club })
  });

  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const data = await response.json();
  return data
}

export async function createClub(club, categories, description) {
  const response = await fetch(`${link}/api/create/club`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ club, categories, description })
  });

  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const data = await response.json();
  return data
}

export async function processEvent(event, club) {
  const response = await fetch(`${link}/api/process/events`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ event, club })
  });

  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const data = await response.json();
  return data
}

export async function searchEvents(event, club, date) {
  const response = await fetch(`${link}/api/search/events`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ event, club, date })
  });

  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const data = await response.json();
  return data
}

export async function searchClubs(club, categories) {
  const response = await fetch(`${link}/api/search/clubs`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ club, categories })
  });

  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const data = await response.json();
  return data
}

export async function getCategories() {
  const response = await fetch(`${link}/api/categories`);

  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const data = await response.json();
  return data
}
