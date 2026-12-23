{
const d = db.getSiblingDB('TMS_DB');
for (const name of ['course_content','learner_feedback','activity_log']) {
 if (!d.getCollectionNames().includes(name)) d.createCollection(name);
}
const validator = {$jsonSchema:{bsonType:'object',required:['learner_id','rating','feedback'],properties:{learner_id:{bsonType:'int'},rating:{bsonType:'int',minimum:1,maximum:5},feedback:{bsonType:'string'}}}};
if (d.getCollectionNames().includes('validated_feedback')) d.runCommand({collMod:'validated_feedback',validator,validationLevel:'strict',validationAction:'error'});
else d.createCollection('validated_feedback',{validator});
}
