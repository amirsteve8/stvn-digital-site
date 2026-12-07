// Where each website form saves in Airtable: one table per form.
// field: [form input name, Airtable column, column type]. Every table also gets "Page" and "Submitted at".
export const TABLES = {
  "Project Requests": {
    status: ["New", "Contacted", "Won", "Passed"],
    fields: [
      ["name", "Name", "text"], ["email", "Email", "email"], ["phone", "Phone", "phone"], ["company", "Business", "text"],
      ["needs", "Looking for", "long"], ["budget", "Budget", "text"], ["details", "Details", "long"],
    ],
  },
  "Contact Messages": {
    status: ["New", "Replied"],
    fields: [["name", "Name", "text"], ["email", "Email", "email"], ["message", "Message", "long"]],
  },
};
export const MAX_FILE_BYTES = 4 * 1024 * 1024;

// Airtable column definitions for a table: used to create a missing table on first use
const TYPES = {
  text: { type: "singleLineText" }, long: { type: "multilineText" }, email: { type: "email" },
  phone: { type: "phoneNumber" }, url: { type: "url" }, file: { type: "multipleAttachments" },
};
export function columns(def) {
  const cols = def.fields.map(([, name, type]) => ({ name, ...TYPES[type] }));
  if (def.status) cols.push({ name: "Status", type: "singleSelect", options: { choices: def.status.map((name) => ({ name })) } });
  cols.push({ name: "Page", type: "singleLineText" });
  cols.push({ name: "Submitted at", type: "dateTime", options: { dateFormat: { name: "us" }, timeFormat: { name: "12hour" }, timeZone: "America/New_York" } });
  return cols;
}
