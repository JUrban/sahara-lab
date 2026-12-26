'use strict';
const assert=require('node:assert/strict');
const {entry,match}=require('../docs/assets/read.js');
const list=[
 entry('idea-37','Idea 37','Collect the fog','Moroccan plots and a fog collector.'),
 entry('idea-26','Idea 26','Keep a foggara open','Oasis wells and hand tools'),
 entry('idea-07','Idea 07','Zaï pits','Burkina Faso'),
 entry('ref-E04','E04','Running a desalinated factory','English'),
 entry('ch-05','Ch. 05','Oases','37 gardens')
];
for(const [q,expected] of [
  ['fog',['idea-37']], ['foggara',['idea-26']], ['morocco fog',['idea-37']],
  ['zaï',['idea-07']], ['zai',['idea-07']], ['desalination',['ref-E04']],
  ['7',['idea-07']], ['37',['idea-37','ch-05']], ['E04',['ref-E04']], ['???',[]],
  ['qanats',['idea-26']], ['desert',[]]
])assert.deepEqual(match(list,q).map(x=>x.id),expected);
console.log('Reader search verified: aliases, accents, numbers, references and complete words.');
