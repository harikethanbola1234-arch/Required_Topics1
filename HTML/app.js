// Define angular module
var app = angular.module("myApp",[]);

// Custom Structural Directive : Repeat
app.directive('repeat',function(){
	return {
		transclude: "element",
		priority: 1000,
		terminal: true,
		link: function(scope,element,attrs,ctrl,transclude){
			var times = parseInt(attrs.repeat,10);
			for(var i=0; i<times; i++){
				var childScope = scope.$new();
				childScope.$index = i;
				transclude(childScope, function(clone){
					element.parent().append(clone);
				})
			}
		}
	}
});