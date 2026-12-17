import {readFileSync} from 'node:fs';
import {parse} from 'yaml';
const rows = parse(readFileSync('../_data/citations.yaml','utf8'));
export const papers = rows.sort((a,b)=>b.date.localeCompare(a.date));
