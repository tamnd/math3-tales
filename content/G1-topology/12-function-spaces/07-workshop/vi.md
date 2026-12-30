---
title: Bàn thợ trên tàu
form: 2
quote: "Cứ việc vuốt phẳng chỗ này. Tôi cũng đang định đi chỗ khác."
by: "Nếp nhăn trên khăn"
---

Trong lớp giấy nâu là một chiếc bàn thợ vừa đủ đặt lên hai đầu gối. Bàn bật mở đánh tách một tiếng, đúng lúc đèn trong toa sáng lên và đường hầm nuốt chửng đoàn tàu. Trên bàn là mấy dãy máy bằng đồng, mỗi cỗ chỉ nhỏ bằng hạt mơ, tay quay bé đến mức phải dùng móng tay mà quay. Bên cạnh có một dải kính, một chiếc khăn bếp và một tập giấy kẻ ô. Trên nắp hộp, ông Ascoli dặn rằng đồ ở đây không hỏng được đâu, nên xin quý khách cứ thử. Con mèo Euclid vẫn ngủ. Vậy thì ta thử thôi.

## Phòng thí nghiệm

### 1. Dải kính

Mỗi dãy máy trên chiếc bàn nhỏ có một giới hạn, và dải kính nằm đè lên giới hạn ấy, phủ thêm $0{,}1$ phía trên và $0{,}1$ phía dưới. Một cỗ máy nằm gọn dưới kính nếu mọi câu trả lời của máy đều ở trong dải, với tất cả số đưa vào cùng một lúc. Có bốn dãy:

- các máy $\frac xn$, số đưa vào từ $0$ đến $1$;
- các lũy thừa $x^n$, số đưa vào từ $0$ đến $1$; tại số $1$ giới hạn là $1$, nên ở đó kính nằm quanh $1$;
- vẫn các lũy thừa ấy, nhưng số đưa vào chỉ từ $0$ đến $0{,}9$;
- ngọn núi của truyện 12.4, đỉnh cao $1$ đặt tại $\frac1n$, còn từ $\frac2n$ trở đi thì trả lời $0$.

Tại từng số đưa vào riêng lẻ, dãy nào rồi cũng ổn định. Nhưng chỉ thế thôi thì chưa chắc đã nằm gọn được dưới kính.

::: {.play #machine-row}
![](figs/01-vi.svg)

**Trong bốn dãy máy, dãy nào nằm gọn được dưới kính, và từ cỗ máy thứ mấy?** Bạn hãy đoán thành tiếng, chọn một dãy, rồi tăng dần số $n$. Chấm màu cam là một số đưa vào mà bạn có thể dời đi.

Làm trên giấy thì thế này. Với mỗi dãy máy, vẽ một hình vuông mười ô nhân mười ô, số đưa vào chạy sang phải, câu trả lời chạy lên trên. Vẽ các máy với $n=1$, $2$, $5$ và $10$. Rồi cắt một dải giấy cao hai ô, đặt sao cho đường giữa của dải trùng với giới hạn. Còn chỗ nào thò ra ngoài?
:::

Kết quả ở ngay dưới đây. Bạn đoán xong hãy đọc.

| Dãy máy | Sai số tại 0,5 khi n = 1; 2; 5; 10; 40 | Sai số lớn nhất của máy n | Nằm gọn dưới kính |
|---|---|---|---|
| $\frac xn$ | 0,5; 0,25; 0,1; 0,05; 0,0125 | $\frac1n$ | từ máy 10 trở đi |
| $x^n$ | 0,5; 0,25; 0,031; 0,001; gần bằng 0 | không có sai số nào lớn nhất, muốn gần 1 đến đâu cũng có | không bao giờ |
| $x^n$ đến 0,9 | như trên | $0{,}9^n$ | từ máy 22 trở đi |
| ngọn núi | 0,5; 1; 0; 0; 0 | 1 | không bao giờ |

Tại số $0{,}5$, máy $2$ của ngọn núi sai nhiều nhất, vì đỉnh núi đứng đúng chỗ ấy. Nhưng từ máy $4$ trở đi, ngọn núi không sai chút nào ở đó, điều mà ba dãy kia không làm được. Vậy mà không bao giờ ngọn núi nằm gọn được dưới kính. Các lũy thừa thì được cứu, chỉ cần cắt bỏ một phần mười cuối của con đường. Chính những số ở sát $1$ đã níu chúng lại: số càng gần $1$ thì càng phải chờ lâu, câu trả lời ở đó mới nhỏ.

### 2. Nếp nhăn trên khăn

Bạn cần một chiếc khăn dài ít nhất $65$ xăng-ti-mét, một cái bàn và hai chiếc thìa. Trải khăn ra cho phẳng. Hai chiếc thìa chỉ để đánh dấu, nên đặt chúng trên bàn, bên cạnh khăn: một chiếc ở đầu bên trái, chiếc kia cách đó $45$ xăng-ti-mét về bên phải. Bây giờ hãy dồn một nếp nhăn ở gần chiếc thìa bên trái, cao chừng bề ngang ngón tay cái, tức $2$ xăng-ti-mét, rồi dùng cạnh bàn tay đẩy nếp nhăn sang phải, mỗi lần $10$ xăng-ti-mét. Lúc đầu chỉ nhìn một chỗ, chẳng hạn chỗ cách thìa bên trái $30$ xăng-ti-mét. Sau đó nhìn cả đoạn giữa hai chiếc thìa.

![Hình 1. Chiếc khăn nhìn từ bên cạnh, sau 1, 3 và 5 lần đẩy. Hai chiếc thìa nằm trên bàn, phía trước khăn. Nếp nhăn không nhỏ đi, chỉ chạy ra xa.](figs/02-vi.svg)

| Số lần đẩy | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Độ cao tại chỗ 30 cm | 0 | 0 | 2 | 0 | 0 | 0 |
| Chỗ cao nhất giữa hai chiếc thìa | 2 | 2 | 2 | 2 | 0 | 0 |
| Chỗ cao nhất trên cả chiếc khăn | 2 | 2 | 2 | 2 | 2 | 2 |

Khăn nhà bạn có mép, đến mép thì nếp nhăn rơi khỏi bàn. Hãy tưởng tượng một chiếc khăn không có mép. Khi ấy chỗ nào rồi cũng phẳng, đoạn nào giữa hai chiếc thìa rồi cũng phẳng, chỉ là muộn hơn. Còn cả chiếc khăn thì không bao giờ phẳng. Đó chính là ba viên thanh tra ở truyện 12.3. Người thứ nhất hỏi từng chỗ một, người thứ hai hỏi từng đoạn compact, người thứ ba hỏi tất cả cùng một lúc, và chỉ người thứ ba chê khăn còn nhăn mà trả lại.

### 3. Bốn tiếng qua điện thoại

Trò này dành cho hai người, với giấy kẻ ô và hai cây bút chì. Mỗi người lấy một mảnh giấy rộng bốn ô, cao tám ô, và đánh dấu điểm xuất phát ở giữa cạnh trái, đúng vào một góc ô. Bạn bí mật vẽ một đường từ điểm xuất phát sang cạnh phải, vẽ một mạch. Đường ấy ngoằn ngoèo thế nào cũng được, miễn là tuân theo điều luật thứ hai của ông Ascoli ở dạng nghiêm ngặt sau đây: không chỗ nào dốc hơn đường chéo của một ô.

Bây giờ nhìn vào bốn đường kẻ dọc nằm sau điểm xuất phát. Trên mỗi đường kẻ, chọn góc ô gần đường của bạn nhất, và nếu hai góc cách đều thì lấy góc trên. Từ đường kẻ này sang đường kẻ tiếp theo, góc ô ấy lên một ô, đi ngang, hoặc xuống một ô, như ở truyện 12.5. Vậy chỉ cần ba tiếng "lên", "ngang" và "xuống". Mỗi bước hãy đọc một tiếng qua điện thoại, tất cả là bốn tiếng, và không nói gì thêm. Người kia cứ theo đó mà vẽ một đường gấp khúc. Đường của bạn và đường gấp khúc có thể cách nhau bao xa?

![Hình 2. Bên trái là một đường giữ đúng luật, cùng đường gấp khúc vẽ theo bốn tiếng "lên, lên, ngang, xuống". Bên phải là một đường phạm luật. Bốn tiếng của đường ấy là "ngang, ngang, ngang, ngang".](figs/03-vi.svg)

Chồng hai tờ giấy lên nhau rồi áp vào cửa kính mà xem. Khoảng hở không bao giờ quá một ô. Trên các đường kẻ dọc, khoảng hở nhiều nhất là nửa ô, vì góc ô gần nhất không bao giờ ở xa hơn thế. Còn ở giữa hai đường kẻ, hãy xét một bước mà đường gấp khúc đi lên. Đường ấy lên dốc hết mức luật cho phép, nên đường của bạn chỉ có thể tụt lại hoặc theo kịp. Vì thế ở giữa bước, khoảng hở không lớn hơn khoảng hở ở đầu nào hở nhiều hơn, tức là không quá nửa ô. Lúc đi xuống cũng vậy. Nếu đường gấp khúc nằm ngang thì đường của bạn có thể tách ra thêm nửa ô nữa, rồi phải quay về.

Có tất cả $3\cdot3\cdot3\cdot3=81$ lời nhắn. Chỉ $81$ đường gấp khúc mà đã ở gần toàn bộ các đường giữ đúng luật, dù những đường ấy nhiều vô hạn. Muốn gần hơn nữa thì dùng ô nhỏ hơn. Đó là phần cốt lõi của định lý Ascoli. Sau đó hãy chơi ván thứ hai, lần này được vẽ dốc tùy thích. Bây giờ một đường có thể vọt lên giữa hai đường kẻ dọc rồi về kịp lúc, và chiếc điện thoại chẳng hay biết gì.

## Câu đố

Mấy câu đầu thì nhẹ. Câu cuối là một chứng minh nhỏ.

1. Viết các chữ in hoa C, I, O, T, X và Y bằng bút nét mảnh, không thêm chân chữ. Những chữ nào là cùng một vùng đất, nếu được uốn mà không được xé và dán?
2. Trong dãy $\frac xn$ phải đi đến máy nào để sai số không quá $0{,}02$, với mọi số đưa vào từ $0$ đến $1$? Với mọi số từ $0$ đến $8$? Còn trên cả con đường vô tận?
3. Máy thứ $n$ trả lời $0$ khi số đưa vào nhỏ hơn $\frac12$, và trả lời $\frac1n$ từ $\frac12$ trở đi. Vậy máy nào cũng có một cú nhảy. Giới hạn là gì, và dãy máy có hội tụ đều không? Điều này có trái với ba tấm ván của truyện 12.2 không?
4. Máy thứ $n$ trả lời $1-nx$ chừng nào số ấy còn dương, sau đó trả lời $0$. Số đưa vào chạy từ $0$ đến $1$. Giới hạn là gì? Không cần tính toán, hãy chỉ ra rằng dãy máy không hội tụ đều.
5. Có bao nhiêu cỗ máy liên tục nhận số từ $0$ đến $1$ và chỉ trả lời $0$ hoặc $1$? Nếu số đưa vào chỉ là các phân số từ $0$ đến $1$ thì có bao nhiêu máy?
6. Trong các họ máy sau đây, với số đưa vào từ $0$ đến $1$, họ nào xếp được vào chiếc vali của ông Ascoli, còn các họ kia phạm điều luật nào? (a) Mọi máy $x+c$, với $c$ là số bất kỳ. (b) Mọi máy $cx$, với $c$ từ $0$ đến $1$. (c) Dãy $x$, $2x$, $3x$, vân vân.
7. Các máy $x^n(1-x)$ nhận số từ $0$ đến $1$. Hãy chứng tỏ máy thứ $n$ không bao giờ trả lời lớn hơn $\frac{1}{n+1}$. Vậy dãy này hội tụ đều, dù riêng $x^n$ thì không. Gợi ý: trong tổng $1+x+x^2+\dots+x^n$, mỗi số hạng trong $n+1$ số hạng đều không nhỏ hơn $x^n$. Nhân cả tổng với $1-x$ thì được gì?
8. Máy thứ $n$ là $\left(x+\frac1n\right)^2$, với mọi số trên con đường vô tận. Giới hạn là gì? Hội tụ có đều trên cả con đường không? Có đều trên đoạn từ $0$ đến $10$ không?
9. Các máy liên tục $f_n$ hội tụ đều đến $f$, còn các số đưa vào $x_n$ đi đến $x$. Hãy chứng tỏ $f_n(x_n)$ đi đến $f(x)$. Với người cưỡi trên đỉnh núi, lý lẽ ấy hỏng ở đâu?

::: {.answers}
**Lời giải.**

1. C và I là cùng một vùng đất, T và Y cũng vậy. Hai chữ O và X không giống chữ nào. Hãy bỏ đi một điểm: O luôn còn liền một mảnh. C và I còn nhiều nhất hai mảnh. T và Y rời thành ba mảnh ở chỗ rẽ, X rời thành bốn mảnh ở chỗ giao nhau.
2. Tại số $x$, sai số là $\frac xn$, và sai số lớn nhất nằm ở số đưa vào lớn nhất. Vậy cần $n=50$ khi số đưa vào đến $1$, và $n=400$ khi số đưa vào đến $8$. Trên con đường vô tận thì không $n$ nào đủ, vì tại số $n$ sai số luôn là $1$.
3. Giới hạn là máy $0$, sai số lớn nhất là $\frac1n$, nên dãy máy hội tụ đều. Không có gì trái cả. Ba tấm ván nói rằng các máy liên tục có giới hạn liên tục. Chúng không nói các máy có cú nhảy thì cho ra cái gì.
4. Tại $0$ câu trả lời luôn là $1$, còn tại mọi số khác, từ lúc nào đó câu trả lời là $0$. Vậy giới hạn có một cú nhảy tại $0$. Mọi máy trong dãy đều liên tục. Nếu dãy hội tụ đều thì giới hạn cũng phải liên tục.
5. Chỉ có hai: luôn trả lời $0$, và luôn trả lời $1$. Các số từ $0$ đến $1$ liền một mảnh, mà một cỗ máy liên tục không thể cho một mảnh hai câu trả lời khi ở giữa hai câu ấy chẳng có gì. Với các phân số thì có vô số máy. Hãy cắt tại một số bất kỳ không phải phân số, chẳng hạn một nửa căn bậc hai của $2$, rồi trả lời $0$ ở bên dưới và $1$ ở bên trên.
6. (a) phạm điều luật 1, vì tại mỗi số đưa vào, các câu trả lời không bị chặn. Họ này giữ điều luật 2, vì các máy đều đi lên nhanh như nhau. (b) giữ cả hai điều luật và xếp được. (c) phạm cả hai: tại số $1$ các câu trả lời là $1,2,3$ và cứ thế tăng mãi, còn ở gần $0$ thì không đoạn nào đủ ngắn cho tất cả các máy.
7. Mỗi số hạng trong $n+1$ số hạng $1,x,\dots,x^n$ đều không nhỏ hơn $x^n$. Vậy $(n+1)x^n(1-x)\le(1+x+\dots+x^n)(1-x)=1-x^{n+1}\le1$. Thừa số $1-x$ ghìm lại đúng những chỗ mà các lũy thừa chậm chạp.
8. Giới hạn là $x^2$, còn sai số là $\frac{2x}{n}+\frac1{n^2}$. Trên con đường vô tận, với $n$ nào thì sai số cũng không bị chặn, nên hội tụ không đều. Trên đoạn đã cho, sai số không quá $\frac{20}{n}+\frac1{n^2}$, và số này đi đến $0$. Với $n=100$ thì đó là $0{,}2001$.
9. Hãy đi hai bước, từ $f_n(x_n)$ đến $f(x_n)$, rồi từ đó đến $f(x)$. Bước thứ nhất không quá sai số lớn nhất của $f_n$, dù $x_n$ ở đâu, và sai số ấy đi đến $0$. Bước thứ hai đi đến $0$ vì $f$ liên tục. Với người cưỡi trên đỉnh núi, bước thứ nhất hỏng: tại số $\frac1n$, lần nào ngọn núi cũng lệch khỏi giới hạn đúng $1$.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Hàm số có thể là một điểm không? | Có, một điểm của $Y^X$. Các hàm liên tục là các điểm của $C(X,Y)$ | Hai máy có cùng câu trả lời là một điểm |
| Thế nào là gần, nếu thử từng số riêng lẻ? | Hội tụ điểm, tức tô pô tích | Giới hạn của các máy liên tục có thể có cú nhảy |
| Thế nào là gần, nếu thử mọi số cùng một lúc? | Hội tụ đều: độ lệch lớn nhất đi đến $0$ | Trên con đường vô tận, ít dãy làm được việc này |
| Thế nào là gần, nếu thử trên các đoạn compact? | Tô pô compact-mở, với các cánh cổng $V(K,U)$ | Chỉ các đoạn mới được tính, ở xa máy vẫn có thể quậy |
| Hàm số và số đưa vào có được thay đổi cùng lúc không? | Được, nếu $X$ compact địa phương và Hausdorff, và ta thử bằng cánh cổng | Với hội tụ điểm, người cưỡi núi cứ ở mãi trên đỉnh |
| Máy có hai khe là gì? | Là máy làm ra máy. Nếu khe thứ nhất nhận thời gian thì máy ấy giao ra một cuốn phim, và con đường đi giữa các máy đó là một đồng luân | Muốn đi chiều ngược lại, khe thứ hai cũng cần điều kiện ấy |
| Đám đông máy nào xếp được vào vali? | Đám đông bị chặn từng điểm và đồng liên tục | Đóng và bị chặn thì chưa đủ |

::: {.verse}
**Chiếc bàn thợ nhỏ**

| Máy đồng nhỏ tựa hạt mơ,
| Kính nằm đè xuống, ta chờ, ta trông.
| Hai đoàn nằm gọn bên trong,
| Núi kia đứng sững, vẫn không chịu vào.
|
| Chiếc khăn vuốt phẳng chỗ nào,
| Nếp nhăn chạy trốn, nhô cao đằng này.
| Đầu dây bốn tiếng đến tay,
| Vẽ ra một nét giống ngay đường mình.
|
| Đường hầm hết, ló bình minh,
| Cất bàn thợ nhỏ, xình xình về ga.
:::

## Cánh cửa tiếp theo

Tàu ra khỏi đường hầm khi trời đã hửng sáng. Oliver rút chiếc thước chống cửa sổ ra, và cửa sổ sập xuống lần cuối. Rồi đến nhà ga có chiếc đồng hồ lúc nào cũng chậm bốn phút, đến con phố quen, đến cánh cửa bếp.

Trên khung cửa bếp có những vạch bút chì. Oliver đứng áp lưng vào đó, Alice đặt thước nằm ngang trên đầu cậu rồi kẻ một vạch mới. Từ mùa xuân đến giờ cậu đã cao thêm hai xăng-ti-mét. Cậu nhìn hai vạch hồi lâu, rồi muốn biết xứ Topolia sẽ nói gì về chuyện này. Alice đi quanh cậu một vòng. Cậu vẫn liền một mảnh. Không chỗ nào bị xé, không chỗ nào dán thêm, và mỗi điểm trên người cậu vẫn ở cạnh những hàng xóm cũ. Theo Topolia, cô bảo, cậu chẳng thay đổi gì cả.

![Hình 3. Cửa bếp buổi sáng. Chiếc thước thấy hai xăng-ti-mét, còn Topolia thấy vẫn là Oliver ấy.](figs/04-vi.svg)

Có lúc cần đến thước, và cũng có lúc nên để thước trong túi. Ở một vùng đất không có thước, ta biết được những gì còn lại khi mọi độ dài thay đổi. Sau một mùa hè như thế, ta lại lấy thước ra, và biết rõ hơn mình đang hỏi nó điều gì.

Buổi tối, Alice dốc hết các túi áo ra bàn bếp. Có một mẩu dải giấy chỉ có một mặt, một cỗ máy nhỏ bằng hạt mơ vẫn còn kêu ro ro, và phần còn lại của cuộn dây. Cô buộc sợi dây thành một vòng quanh chân bàn rồi kéo. Chừng nào bàn còn đứng trên sàn thì vòng dây không tuột ra được. Cô buộc một vòng khác ở bên cạnh chân bàn, vòng này tuột ra ngay. Giữa hai vòng dây có một chỗ khác nhau mà không dòng nào trong hộ chiếu hỏi đến. Cô quấn sợi dây quanh chân bàn hai lần, rồi ba lần, và bắt đầu đếm.

Muốn đếm các lỗ thủng thì làm thế nào?
