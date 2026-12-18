import citations from './data/citations.yaml?raw';
import {parse} from 'yaml';
const rows = parse(citations);
export const papers = rows.sort((a,b)=>b.date.localeCompare(a.date));
