var data = require('./data.json');
			console.log(data['size'][0])
for(var i=0;i<data['size'][0];i++){
				for(var j=0;j<data['size'][1];j++){
					console.log("<span style=\"color:" + data['colour'][j*data['size'][0]+i] + ";\">" + data['chars'][j*data['size'][0]+i] + "</span>");	
				}
				console.log("<br>")
			}
