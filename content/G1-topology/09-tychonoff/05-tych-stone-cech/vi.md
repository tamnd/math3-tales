---
title: Vô tận là chẵn hay lẻ?
form: 2
quote: "Quán không có phòng nhìn ra cột mốc cuối cùng. Mong quý khách thông cảm."
by: "Nội quy Quán Vô Tận"
---

Con đường không vào được vali là vì thiếu hai đầu. Ông Bernard nghĩ bụng: thiếu đầu thì ta làm thêm đầu. Và ông bắt đầu rất khiêm tốn, bằng một quán trọ.

Con đường chạy qua cung điện có các cột mốc: mốc $0$ ở ngay cổng, về phía đông là $1,2,3,\dots$, về phía tây là $-1,-2,-3,\dots$ Con đường này không compact. Hãy trải một tấm thảm từ $-1$ đến $1$, một tấm từ $-2$ đến $2$, một tấm từ $-3$ đến $3$, cứ thế mãi. Không có hữu hạn tấm nào trong số ấy phủ kín được con đường.

Quán tên là Quán Vô Tận, và ông Bernard đặt cho quán một luật duy nhất. *Tấm thảm nào trải trong quán thì cũng phải phủ cả con đường, chỉ được chừa ra một khúc hữu hạn.* Thế là đủ. Giả sử có người phủ con đường và quán trọ bằng những tấm thảm mở. Trong đó có một tấm nằm ở quán. Phần tấm này chừa ra nằm gọn trong một khúc hữu hạn có đủ hai đầu, mà khúc như thế thì hữu hạn tấm thảm là phủ xong. Vậy là con đường cùng với quán đã compact.

Oliver và Alice đi thử. Hai bạn đứng tựa lưng vào nhau ở mốc $0$, rồi cậu đi về phía tây, cô bé đi về phía đông. Làm sao họ đến được cuối đường trước bữa tối thì không ai rõ. Chỉ biết rằng đến giờ ăn, hai người cùng đẩy cửa quán, mỗi người từ một phía, và ai cũng đinh ninh là bạn mình đã quay đầu lại.

![Hình 1. Một quán trọ cho cả hai đầu. Con đường cùng với quán trọ là một đường tròn.](figs/01-vi.svg)

::: {.verse}
**Quán Vô Tận**

| Cậu đi về phía tây,
| Cô bước về phía đông,
| Đi hết cả một ngày,
| Gió lùa vào bụng không.
|
| Cuối đường chung một quán,
| Một bậc, một ngọn đèn.
| Cửa mở, hai người bạn
| Cùng kêu: "Ơ, người quen!"
:::

Đó là **compact hóa một điểm** ở Chương 5. Cách này thêm vào ít hết mức có thể. Nhưng chẳng bao lâu chủ quán đã thấy như thế là quá ít.

## Bức tường bên đường

Dọc con đường có một bức tường, và mùa hè nào người ta cũng sơn lại. Độ sáng của màu sơn là một số từ $0$ đến $1$: $0$ là đen, $1$ là trắng, $\frac12$ là xám vừa. Một *bức tranh* cho mỗi chỗ trên đường một độ sáng, và không ở đâu độ sáng được nhảy vọt. Vậy một bức tranh là một hàm số liên tục $u$ từ con đường vào $[0,1]$.

Mùa hè thứ nhất, bức tường đen ở tít phía tây và trắng ở tít phía đông. Ở cổng, tường màu xám. Ở mốc $9$, độ sáng là $0{,}95$, còn ở mốc $-9$ là $0{,}05$. Chủ quán muốn vẽ tiếp bức tranh ấy lên tường quán mình. Khách từ phía đông đòi màu trắng, khách từ phía tây đòi màu đen. Ông chọn màu nào thì cũng có một bên bị nhảy. Bức tranh không kéo dài vào quán được.

![Hình 2. Mùa hè thứ nhất. Càng về phía đông tường càng gần trắng, càng về phía tây càng gần đen, nên một quán không thể có độ sáng hợp với cả hai bên. (Chỉ có một quán thôi. Quán được vẽ hai lần vì đi phía nào cũng tới.)](figs/02-vi.svg)

Ông Bernard dựng thêm quán thứ hai. Giờ có Quán Tây màu đen và Quán Đông màu trắng. Yên ổn được đúng một năm. Mùa hè thứ hai, tường được sơn thành sóng: trắng ở mọi mốc chẵn, đen ở mọi mốc lẻ, ở giữa thì xám, cứ thế không dứt. Vậy Quán Đông có độ sáng bao nhiêu? Càng đi về phía đông, tường cứ trắng rồi đen, đen rồi lại trắng. Alice bảo phải có ai quyết định xem vô tận là chẵn hay lẻ. Chủ quán chịu, không biết.

![Hình 3. Mùa hè thứ hai. Đi về phía đông bao xa thì trắng và đen vẫn cứ trở lại.](figs/03-vi.svg)

Đoán được ngay chuyện sẽ đi tới đâu. Bức tranh thứ nhất cần hai điểm cuối, tranh sóng cần nhiều hơn, và mùa hè sau lại có người nảy ra ý mới. Ông Bernard muốn thêm điểm cuối cho con đường một lần cho xong, sao cho *mọi* bức tranh đều kéo dài được tới đó. Nhưng ai biết những điểm cuối như thế trông ra sao?

## Bản kê các độ sáng

Giáo sư Abel bảo mọi người tạm quên chuyện các điểm cuối nằm ở đâu. Chỉ nên hỏi đứng ở đó thì thấy những độ sáng nào.

Họ bắt đầu với những chỗ bình thường. Mỗi chỗ $x$ trên đường được một địa chỉ, và địa chỉ này có một cửa cho mỗi bức tranh, kể hết mọi bức tranh mà có người vẽ ra được. Sau cửa của bức tranh $u$ là độ sáng $u(x)$. Đây là ba cửa trong số đó: hai cửa cho hai mùa hè, một cửa cho bức tường xám từ đầu đến cuối.

| Chỗ | Mùa hè thứ nhất | Tranh sóng | Toàn xám |
|---:|---:|---:|---:|
| $0$ | $0{,}5$ | $1$ | $0{,}5$ |
| $1$ | $0{,}75$ | $0$ | $0{,}5$ |
| $2$ | khoảng $0{,}833$ | $1$ | $0{,}5$ |
| $100$ | khoảng $0{,}995$ | $1$ | $0{,}5$ |
| $101$ | khoảng $0{,}995$ | $0$ | $0{,}5$ |

Vậy là con đường đã dọn vào một cung điện. Mỗi bức tranh có một cửa, sau mỗi cửa treo một sợi dây từ $0$ đến $1$. Không hành lang nào chứa nổi chừng ấy cửa, nhưng định lý Tychonoff chẳng hề gì, và cung điện này compact. Con đường nằm trong đó như một sợi chỉ, không đứt chỗ nào, cũng không dính chỗ nào vào nhau, vì có đủ nhiều bức tranh. Với mỗi chỗ và mỗi khúc mở quanh chỗ ấy, có một bức tranh trắng ở đúng chỗ ấy và đen ở ngoài khúc. (Chương 7 gọi điều này là **hoàn toàn chính quy**.)

Mẹo nằm cả ở bước này. Hãy thêm vào sợi chỉ mọi địa chỉ mà sợi chỉ đến gần được, nghĩa là khu nào quanh địa chỉ ấy cũng chứa một chỗ trên đường. Chương 1 gọi việc này là lấy bao đóng. Kết quả gọi là **compact hóa Stone-Čech**, và với một không gian $X$ thì viết là $\beta X$. Đó là một phần đóng của một cung điện compact, nên cũng compact.

## Một điểm cuối trông ra sao

Mỗi điểm mới là một địa chỉ như mọi địa chỉ khác, tức là một bản kê, mỗi bức tranh một độ sáng. Không phải bản kê nào cũng được nhận. Khu nào quanh địa chỉ ấy cũng phải chứa một chỗ trên đường, mà một khu chỉ nêu tên hữu hạn cửa. Vậy phép thử là thế này: *hãy chọn hữu hạn bức tranh tùy ý và một sai số nhỏ tùy ý. Khi ấy ở đâu đó trên đường phải có một chỗ mà tường có gần đúng những độ sáng này, trong tất cả các bức tranh đã chọn cùng một lúc.* Một bản kê như thế ghi lại một điều con đường làm thật, làm đi làm lại, hoặc càng đi xa càng làm giống hơn.

Hãy thử với ba cửa.

- *Trắng, trắng, xám*, tức là $(1;1;0{,}5)$. Không chỗ nào có đúng những độ sáng này, vì tranh mùa hè thứ nhất không bao giờ trắng hẳn. Nhưng ở mốc $100$ cả ba đều đúng, sai không quá $0{,}005$, và ở mốc $1000$ thì sai không quá $0{,}0005$. Bản kê này được nhận. Con đường có những điểm cuối mở đầu như thế, và ta gọi đó là những điểm cuối chẵn.
- *Trắng, đen, xám*, tức là $(1;0;0{,}5)$. Hãy đến mốc $101$, mốc $1001$, và cứ thế. Vậy cũng có những điểm cuối lẻ.
- *Xám, đen, xám*, tức là $(0{,}5;0;0{,}5)$. Tranh mùa hè thứ nhất chỉ xám vừa ở gần mốc $0$, mà ở đó tranh sóng lại trắng. Trên đường không có chỗ nào như vậy, gần giống cũng không. Bản kê này không phải là một điểm của $\beta X$.

![Hình 4. Mỗi cột là một địa chỉ, nhìn qua ba cửa. Hai cột bên phải là của hai điểm cuối mới. Không cột nào của con đường giống hệt chúng, nhưng có những cột giống đến mức nào tùy bạn muốn.](figs/04-vi.svg)

Hình tiếp theo vẽ chính sợi chỉ, dù chỉ nhìn qua hai cửa. Về bên phải, sợi chỉ cứ lên xuống mãi giữa trắng và đen, càng lúc càng sát mép mà không chạm vào mép. Về bên trái cũng thế. Bao đóng thêm vào hai mép ấy, trọn từ đen đến trắng.

![Hình 5. Con đường nhìn qua hai cửa: chiều ngang là độ sáng trong tranh mùa hè thứ nhất, chiều đứng là độ sáng trong tranh sóng. Các điểm cuối chẵn ở phía đông nằm trên một góc, các điểm cuối lẻ nằm trên góc khác. Quanh dấu chéo, con đường không hề đi qua.](figs/05-vi.svg)

Không phải điểm cuối nào cũng chẵn hoặc lẻ. Tường cũng cứ xám đi xám lại mãi, nên con đường có những điểm cuối mà ở đó tranh sóng có độ sáng $0{,}3$. Và khi tính tất cả các cửa thì có nhiều điểm cuối hơn hẳn những gì hai mép này cho thấy, vì các cửa khác còn phân biệt chúng với nhau.

## Bức tranh nào cũng kéo dài được

Bây giờ hãy hỏi độ sáng của một bức tranh $u$ bất kỳ tại một điểm cuối mới bất kỳ. Chẳng phải nghĩ ngợi gì. Điểm cuối là một bản kê có một dòng dành cho $u$, vậy cứ đọc dòng ấy. Hai địa chỉ gần giống nhau ở cửa này thì được hai độ sáng gần bằng nhau, nên không có bước nhảy nào. Vì thế bức tranh kéo dài được ra khắp $\beta X$. Trong sách, kéo dài một ánh xạ như vậy gọi là **mở rộng** ánh xạ ấy.

Và chỉ kéo dài được theo một cách. Giả sử có hai người vẽ tiếp cùng một bức tranh theo hai cách, và tại một điểm cuối nào đó họ có hai độ sáng khác nhau. Hai độ sáng khác nhau thì tách được bằng hai mảnh mở, nên ở mọi chỗ gần điểm cuối ấy hai người vẫn còn khác nhau. Nhưng gần điểm cuối nào cũng có những chỗ trên đường, mà ở đó cả hai đều giữ nguyên bức tường cũ.

Không chỉ độ sáng mới kéo dài được. Giả sử ở mỗi chỗ trên đường treo một chiếc đồng hồ một kim, và khi ta đi dọc con đường thì kim không nhảy bao giờ. Tại một điểm cuối mới, kim chỉ vào đâu? Đầu kim nằm ở đâu thì có hai số từ $0$ đến $1$ cho biết: cao bao nhiêu, và lệch sang phải bao nhiêu. Mỗi số ấy là một bức tranh của con đường, nên số nào cũng kéo dài được tới điểm cuối. Tới đó ta đọc được một độ cao và một độ lệch. Hai số đọc được có ứng với một điểm trên vành đồng hồ không? Có, vì ở mọi chỗ gần điểm cuối, đầu kim đều nằm trên vành, mà vành thì đóng. Vậy kim chỉ vào điểm ấy. Thay vành đồng hồ bằng không gian compact Hausdorff nào cũng được, và phần bí mật bên dưới nói rõ cách làm.

## Điểm cuối chẵn, điểm cuối lẻ

Riêng với câu hỏi chẵn hay lẻ thì ta có thể cất con đường đi, chỉ để lại các cột mốc $1,2,3,\dots$, và coi mỗi cột mốc riêng một mình là một tập mở. Bây giờ chẳng gì nhảy vọt được nữa, sơn các cột mốc kiểu nào cũng xong. Chỉ cần xét hai màu đen và trắng. Một bức tranh như thế nêu tên một tập $A$ các cột mốc, đó là những cột màu trắng. Trong bức tranh ấy, một điểm cuối mới phải trắng hoặc đen. Tức là với mỗi tập $A$, điểm cuối trả lời có hoặc không.

Lấy vài câu trả lời bất kỳ thì chúng cùng đúng ở một cột mốc nào đó, vì điểm cuối là thứ mà các cột mốc đến gần được. Không cột mốc nào vừa ở trong $A$ vừa ở ngoài $A$, và cột nào cũng ở một trong hai bên, nên đúng một bên được đáp "có". Cột mốc nào thuộc cả $A$ lẫn $B$ thì thuộc phần chung, và cột mốc nào thuộc $A$ thì thuộc mọi tập rộng hơn. Đó chính là ba điều luật của giọng nói trong ống nói. Vậy mỗi điểm cuối mới *là* một giọng nói như thế. Các điểm của $\beta\mathbb N$ chính là các **siêu lọc** trên $\mathbb N$. Mỗi cột mốc là một giọng nói kể đúng sự thật về mình. Còn mỗi điểm cuối mới đáp "không" với từng cột mốc một, và do đó với mọi nhóm hữu hạn cột mốc. Những siêu lọc ấy gọi là **siêu lọc tự do**.

![Hình 6. Các cột mốc và các điểm cuối mới. Các mốc chẵn cùng với các điểm cuối chẵn làm thành một tập vừa mở vừa đóng, phần còn lại là các mốc lẻ và các điểm cuối lẻ.](figs/06-vi.svg)

Thế là chủ quán có câu trả lời, miễn là ông chỉ hỏi về các cột mốc. Hoặc tập các số chẵn được đáp "có", hoặc tập các số lẻ, và không bao giờ cả hai. *Mỗi điểm cuối mới của các cột mốc đều hoặc chẵn hoặc lẻ.* Còn cả cõi vô tận thì không chẵn cũng không lẻ, vì ở đó có đủ hai loại. Cũng như thế, mỗi điểm cuối đều có số dư khi chia cho $3$, và một điểm cuối chẵn mà chia hết cho $3$ thì chia hết cho $6$, y như mọi con số tử tế khác.

Chuyện này còn có ích thật sự. Dãy $-1,1,-1,1,\dots$ không có giới hạn. Nhưng tại mỗi điểm cuối chẵn dãy có giá trị $1$, và tại mỗi điểm cuối lẻ dãy có giá trị $-1$. Bằng cách này, mọi dãy bị chặn đều có một giá trị tại từng điểm cuối mới, và nếu dãy có giới hạn theo nghĩa thông thường thì mọi điểm cuối mới đều cho đúng giới hạn ấy.

Có bao nhiêu điểm cuối? Nhiều hơn số điểm trên một đường thẳng (con số chính xác là $2^{\mathfrak c}$, trong đó $\mathfrak c$ đếm các điểm của đường thẳng, nhưng ta không chứng minh). Nhưng đừng đòi xem mặt một điểm nào. Muốn biết rằng chúng có thật, ta phải trả bằng bổ đề siêu lọc, ở dòng thứ hai trên hóa đơn của ông Bernard. Không có một tiên đề loại ấy thì không chứng minh nổi là có dù chỉ một điểm. Vì thế trong sách này sẽ không có quy tắc nào chỉ ra được một điểm cuối như vậy.

## Đến đâu thì dừng

| | Một quán | Hai quán | $\beta\mathbb R$ |
|---|---|---|---|
| Số điểm thêm vào con đường | một | hai | nhiều hơn số điểm của đường thẳng |
| Đó là | một đường tròn | một sợi dây có đủ hai đầu | mọi bản kê mà con đường đến gần được |
| Những bức tranh kéo dài được | đi về tây hay về đông đều dồn về cùng một độ sáng | đi về tây thì dồn về một độ sáng, đi về đông thì dồn về một độ sáng | tất cả |

![Hình 7. Ba cách cho con đường một điểm dừng. Từ cách thứ ba, dán mọi điểm cuối mới ở phía tây thành một quán, mọi điểm cuối mới ở phía đông thành một quán, thì được cách thứ hai. Dán hai quán vào nhau nữa thì được cách thứ nhất.](figs/07-vi.svg)

Có ba điều phải coi chừng. Một bức tranh chỉ có độ sáng từ $0$ đến $1$. Còn chính con số ghi trên cột mốc thì lớn mãi không bị chặn, nên không có giá trị nào tại một điểm cuối mới. Điều tiếp theo là phải có đủ nhiều bức tranh. Trong căn phòng sương mù có hai chiếc ghế bành, bức tranh nào cũng có cùng một độ sáng trên cả hai ghế, nên hai ghế nhận cùng một địa chỉ, và vào cung điện rồi thì không còn nhận ra căn phòng nữa. Sau cùng, nếu một không gian đã compact và Hausdorff thì sợi chỉ vốn đã đóng, chẳng có gì mới được thêm vào.

## Con đường đã đi

![Hình 8. Từ một quán trọ đến mọi điểm cuối của con đường.](figs/08-vi.svg)

::: {.verse}
**Hỏi một điểm cuối**

| Đường xa chẳng bước tới nơi,
| Trèo lên đồi ngó, chỉ trời với mây.
| Muốn quen thì hỏi thế này:
| Ở tranh thứ nhất, tối hay sáng màu?
| Chẵn hay là lẻ? Trước sau
| Gật đầu một phía, lắc đầu một bên.
| Bao nhiêu gật lắc ghi lên
| Là ra đúng cái họ tên của mình.
:::

Ông Bernard gấp con đường lại cùng với mọi điểm cuối, đặt lên trên cung điện, và chiếc vali đóng được. Chỉ còn căn bếp là chưa xếp vào, vì mọi người còn phải ăn tối. Một cung điện không có tận cùng thì thử được đến đâu trên một chiếc bàn bếp?

## Bí mật toán học

> **Compact hóa Stone-Čech.** Cho $X$ là không gian hoàn toàn chính quy, và $J$ là tập mọi ánh xạ liên tục $u:X\to[0,1]$. Ánh xạ $e(x)=(u(x))_{u\in J}$ nhúng $X$ vào không gian compact $[0,1]^J$, và $\beta X=\overline{e(X)}$.
>
> **Mở rộng.** Với mỗi ánh xạ liên tục $f:X\to K$ vào một không gian compact Hausdorff, có đúng một ánh xạ liên tục $\bar f:\beta X\to K$ sao cho $\bar f(e(x))=f(x)$ với mọi $x$. Sai khác một phép đồng phôi, $\beta X$ là không gian compact Hausdorff duy nhất có tính chất này và chứa $X$ làm phần trù mật.
>
> **Các số tự nhiên.** $\beta\mathbb N$ là không gian của mọi siêu lọc trên $\mathbb N$. Các tập $\hat A=\{\mathcal U:A\in\mathcal U\}$ làm thành một cơ sở của tô pô, và mỗi tập ấy vừa mở vừa đóng.

Nhúng $X$ nghĩa là tìm lại được $X$, không đổi gì hết, như một phần của không gian kia. Gạch ngang trên $e(X)$ là ký hiệu bao đóng, còn $\bar f$ là ánh xạ mở rộng, tức là $f$ đã được kéo dài. Tập $\hat A$ gồm các cột mốc thuộc $A$ và mọi điểm cuối mới trả lời có với $A$. Một phần của không gian là trù mật nếu mỗi tập mở khác rỗng đều chứa một điểm của phần ấy. Với $K$ bất kỳ thì ta vẽ tranh lên chính $K$. Mỗi bức tranh $g$ của $K$ cho một bức tranh của $X$, có độ sáng $g(f(x))$ tại $x$. Tại một điểm cuối, tất cả các độ sáng ấy làm thành một địa chỉ trong cung điện của $K$, mà $K$ đóng ở đó, nên đấy là địa chỉ của một điểm thuộc $K$. Ta không chứng minh rằng $\beta\mathbb N$ có $2^{\mathfrak c}$ điểm.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Compact hóa một điểm | Hai người đi ngược chiều gặp nhau ở một quán | Làm cho không gian compact mà thêm vào ít nhất |
| Compact hóa Stone-Čech | Mỗi chỗ là bản kê độ sáng của mình trong mọi bức tranh | Làm cho không gian compact mà không mất bức tranh nào |
| Điểm cuối mới | Một bản kê mà con đường làm gần đúng, với bất kỳ nhóm hữu hạn bức tranh nào | Mô tả một điểm không ai đi tới được |
| Mở rộng | Đọc dòng dành cho bức tranh ấy | Kéo dài mọi ánh xạ vào không gian compact Hausdorff |
| $\beta\mathbb N$ | Những điểm cuối hoặc chẵn hoặc lẻ | Cho mỗi dãy bị chặn một giá trị ở vô tận |

## Thử nghĩ xem

1. Một bức tường có độ sáng $1$ ở cổng, và càng đi xa về hai phía thì càng tối, gần đen bao nhiêu cũng được. Bức tranh này có kéo dài được vào một quán chung không? Với độ sáng nào?
2. Một điểm cuối mới của các cột mốc trả lời có với câu *chia hết cho 4*. Điểm ấy trả lời gì với câu *chẵn*? Và với câu *nhỏ hơn một triệu*?
3. Các cột mốc $0,1,2,3,\dots$ được sơn với độ sáng $1,\frac12,0,\frac12,1,\frac12,0,\frac12,\dots$ Tại một điểm cuối mới có thể có những độ sáng nào?

::: {.answers}
**Lời giải.** 1. Được, với độ sáng $0$. Về cả hai phía, tường đến gần màu đen bao nhiêu cũng được, nên một quán là đủ.

2. Với câu *chẵn* thì có, vì câu này rộng hơn. Với câu *nhỏ hơn một triệu* thì không, vì chỉ có hữu hạn cột mốc như vậy.

3. Chỉ có $0$, $\frac12$ và $1$. Ba tập cột mốc ứng với ba độ sáng ấy gộp lại là tất cả, và điểm cuối trả lời có với đúng một trong ba tập.
:::

## Ghi chú lịch sử

**Nhóm seminar họp trong căn hộ.** Năm 1936, Eduard Čech mở một seminar tô pô ở Brno, và trong ba năm nơi này cho ra 26 bài báo. Một trong số đó là bài "On bicompact spaces" năm 1937 của chính ông. Bài báo nghiên cứu những không gian mà Tychonoff đưa ra năm 1930, và ở đó xuất hiện cái mà ngày nay gọi là compact hóa Stone-Čech. Rồi chiến tranh đến, các trường đại học Séc bị đóng cửa. Nhóm seminar chuyển về họp trong căn hộ của một người học trò, Pospíšil, cho đến khi anh bị bắt năm 1941. Bài báo có trước những buổi họp ở căn hộ, nhưng cũng từ chính nhóm người ấy mà ra, và cùng với bài báo là ý tưởng thêm mọi điểm cuối vào một không gian trong một lần.

*Nguồn: MacTutor History of Mathematics, "Eduard Čech".*

**Cái tên thứ hai.** Marshall Stone là người Mỹ, và ông đi đến cùng một thứ từ một phía khác. Ông muốn hiểu sâu hơn nền móng của những kết quả mình đã có về lý thuyết phổ, nên nghiên cứu đại số Boole, nơi người ta tính toán với các tập hợp như Alice tính với có và không. Theo MacTutor, lý thuyết về phép compact hóa này đã nằm trong hai bài báo năm 1934 của ông. Bài báo dài về chuyện ấy ra năm 1937, cùng năm với bài của Čech.

*Nguồn: MacTutor History of Mathematics, "Marshall Harvey Stone"; M. H. Stone, "Applications of the theory of Boolean rings to general topology", Transactions of the American Mathematical Society 41 (1937), trang 375 đến 481.*
