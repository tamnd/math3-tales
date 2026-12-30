---
title: Hai độc giả trên một chiếc ghế
form: 2
quote: "Tôi gặm đúng một đường, trên đúng một cái ghế, mà đến chỗ những hai ông. Lỗi tại cái ghế."
by: "Con mọt sách, thưa với thủ thư"
---

Tiếng thì thầm hóa ra là vì mấy ngọn đèn. Trong phòng đọc ở Topolia, ai cũng được xin một ngọn đèn riêng, và vùng sáng của mỗi ngọn là một **tập mở**: người ngồi trong đó thấy phía nào cũng sáng thêm được một chút, còn đúng mép vùng sáng thì đã tối rồi. Ông khách ở ghế số 2 đang đọc truyện ma nên thích tranh tối tranh sáng. Bà khách ở ghế số 5 đọc sách nấu ăn thì muốn nhìn cho rõ cái bánh. Chẳng ai chịu để đèn của người kia chiếu sang mình.

Oliver rút cây thước, cô bé Alice giữ hộ một đầu. Từ ghế 2 đến ghế 5 là ba mét, nên mỗi ngọn đèn được chiếu xa bằng một nửa, tức là một mét rưỡi. Ngọn thứ nhất chiếu các chỗ từ $0{,}5$ đến $3{,}5$, ngọn thứ hai chiếu từ $3{,}5$ đến $6{,}5$. Chỗ $3{,}5$ nằm trên cả hai mép, thành ra không thuộc vùng sáng nào. Hai vùng sáng không hề gặp nhau.

![Hình 1. Hai độc giả, hai ngọn đèn. Mỗi ngọn chiếu xa bằng nửa khoảng cách. Mép kẻ nét đứt không thuộc về vùng sáng.](figs/01-vi.svg)

Cách chia đôi ấy lúc nào cũng dùng được. Hai người có ngồi cách nhau một mi-li-mét thì mỗi người nhận một ngọn đèn chiếu xa nửa mi-li-mét. Vậy trên đường thẳng, trên mặt phẳng hay trong một căn phòng, hai người khác nhau bao giờ cũng có thể được yên. Thế giới nào mà cứ lấy **hai cư dân khác nhau bất kỳ** cũng tách được như thế thì gọi là thế giới **Hausdorff**: người này có một ngọn đèn, người kia có một ngọn đèn, và hai vùng sáng không có điểm chung.

Nghe thì giống phép lịch sự hơn là toán học. Đã là hai người khác nhau, lẽ nào lại không tách ra được?

## Trong tủ có những đèn gì

Ở Topolia hầu như không ai có thước. Mỗi thế giới có sẵn một danh sách tập mở, và trong tủ chỉ có đúng những ngọn đèn ấy. Với một căn phòng hai ghế $a$ và $b$, ta đọc được trọn danh sách.

| Căn phòng | Đèn có trong tủ | Tách được $a$ với $b$ không? |
|---|---|---|
| Phòng một | đèn rỗng, $\{a\}$, $\{b\}$, $\{a,b\}$ | được: $\{a\}$ và $\{b\}$ không gặp nhau |
| Phòng hai | đèn rỗng, $\{a\}$, $\{a,b\}$ | không: đèn nào chiếu tới $b$ cũng chiếu tới $a$ |
| Phòng ba | đèn rỗng, $\{a,b\}$ | không: chỉ có một ngọn, chiếu tất cả mọi người |

Ba phòng có cùng hai chiếc ghế, vậy mà ở phòng hai và phòng ba thì đừng mong được yên. Hai độc giả ở đó rõ ràng là hai người. Chỉ có điều trong tủ không đủ đèn để người nào cũng có một vùng sáng mà người kia vẫn ở trong tối.

![Hình 2. Ba căn phòng cùng hai chiếc ghế nhưng khác đèn. Chỉ ở phòng một mới tách được hai độc giả.](figs/02-vi.svg)

## Anh em nhà Nought

Có thể bạn nghĩ rằng chỉ phòng chật mới sinh chuyện. Nhưng chiếc ghế dài trong phòng đọc chạy suốt gian sảnh như một đường thẳng không có điểm cuối. Ở chỗ $0$ có đúng một chiếc ghế riêng, và ngồi trên đó là hai anh em nhà Nought. Trong tiếng Anh, "nought" nghĩa là số không, nên cái tên cũng là địa chỉ của họ luôn. Họ là anh em sinh đôi. Họ không ngồi cạnh nhau. Người nào cũng ngồi đúng ở chỗ $0$.

Bạn tự dựng được chiếc ghế ấy. Hãy lấy một đường thẳng, nhấc điểm $0$ ra, rồi đặt vào chỗ trống hai điểm, một điểm là người anh, một điểm là người em. Đèn của người anh chiếu người anh cùng một đoạn ghế ngắn ở hai bên, không chiếu người em. Đèn của người em cũng vậy. Thế là ai cũng có vùng sáng riêng mà người kia không ngồi trong đó, và ông Bernard tưởng như thế là xong.

Nào đã xong. Cứ đưa cho người anh ngọn đèn chiếu xa $\frac1{10}$ về mỗi bên, đưa cho người em ngọn đèn chiếu xa $\frac1{100}$. Chỗ $\frac1{200}$ nằm trong cả hai vùng sáng. Đổi sang đèn chiếu gần hơn thì lại có chỗ gần hơn nữa nằm trong cả hai. Bạn chọn hai ngọn đèn nào cũng thế: ngọn chiếu gần chiếu tới một đoạn ghế ở hai bên chỗ $0$, và ngọn chiếu xa cũng chiếu tới chính đoạn ấy. Hai anh em thì thấy vậy càng ấm cúng.

![Hình 3. Hai anh em sinh đôi ở chỗ 0. Mỗi ngọn đèn chỉ chiếu một người, vậy mà hai vùng sáng nào cũng có chung đoạn ghế ở hai bên.](figs/03-vi.svg)

Rồi đến lượt con mọt sách. Con mọt gặm dọc theo chiếc ghế, lúc ở chỗ $1$, rồi $\frac12$, rồi $\frac13$, rồi $\frac14$, cứ thế mãi. Trong một thế giới không có thước, nói **đi tới** một điểm nghĩa là: dù đặt ngọn đèn nào lên điểm ấy, kể từ một bước nào đó con mọt cũng ở hẳn trong vùng sáng. Vùng sáng như thế còn gọi là một **lân cận** của điểm ấy. Người anh bảo con mọt đã đi tới chỗ mình. Người em cũng bảo thế. Cả hai cùng đúng, và ông Bernard phải đền chỗ ghế bị gặm những hai lần.

Ở một thế giới Hausdorff thì ông chỉ phải đền một lần. Ở đó người ta đưa được cho hai anh em hai ngọn đèn có vùng sáng rời nhau. Nếu con mọt đi tới cả hai người thì rốt cuộc phải ngồi cùng lúc trong cả hai vùng sáng, mà một chỗ như thế thì không có. Vậy **trong một thế giới Hausdorff, mỗi dãy đi tới nhiều nhất một điểm.**

::: {.verse}
**Anh em nhà Nought**

| "Nhà tôi số không," anh nói.
| Em rằng: "Cũng là nhà tôi!
| Ai sang thăm anh tôi đấy
| Là sang nhà tôi mất rồi."
|
| Con mọt đi qua một nửa,
| Phần ba, phần tư, phần mười.
| Càng gần số không hơn nữa,
| Đứng chờ có cả hai người.
:::

## Tấm thảm ông Bernard tự mang đến

Mấy chuyện này thì dính dáng gì tới chiếc vali? Ta đã biết một thế giới xếp được vào vali nếu phủ mở nào cũng chỉ cần giữ lại hữu hạn tấm thảm. Thế giới như vậy gọi là compact. Bây giờ hãy cắt lấy một phần của một thế giới đã xếp vào được. Phần ấy có vào được không?

Không phải phần nào cũng được. Sợi dây đủ hai đầu thì vào vali, bỏ hai điểm đầu mút đi thì phần còn lại phải ở ngoài. Nhưng một phần **đóng** thì bao giờ cũng vào được. Phần $C$ là đóng nếu tất cả những gì ở ngoài $C$ hợp thành một tập mở. Vậy phía ngoài tự nó đã là một tấm thảm, và mọi sự nhờ ở đó. Khách mang thảm đến phủ kín $C$. Ông Bernard xưa nay không góp thảm, hôm nay góp một tấm, phủ tất cả những gì ở ngoài $C$. Bây giờ cả thế giới lớn nằm dưới thảm. Thế giới ấy compact, nên giữ lại hữu hạn tấm là đủ. Rồi ông Bernard lấy tấm của mình về. Tấm ấy chưa từng trùm lên điểm nào của $C$, nên trong $C$ chẳng ai thấy thiếu, và mấy tấm còn lại phủ kín $C$.

![Hình 4. Phần đóng C của sợi dây tô màu cam. Tấm thảm của ông Bernard trùm lên những gì ở ngoài. Lấy tấm ấy đi, C vẫn kín.](figs/04-vi.svg)

Vậy **một phần đóng của một thế giới compact thì compact.** Thế giới lớn phải compact mới được. Đường thẳng vô tận, xét như một phần của chính nó, là tập đóng, vì ngoài nó không còn gì, mà vẫn không compact.

## Ngọn đèn nhỏ nhất trong vài ngọn

Đi theo chiều ngược lại có được không? Nếu một phần $K$ xếp được vào vali thì $K$ có đóng không? Trong một thế giới Hausdorff thì có, và đến đây ta lại cần mấy ngọn đèn.

Lấy sợi dây $K=[0,1]$ và một độc giả $x$ ngồi bên ngoài, ở chỗ $1{,}2$. Ta phải tìm quanh $x$ một khoảng trống không chạm vào $K$. Hãy để $x$ cãi nhau riêng với từng điểm $y$ của sợi dây. Mỗi cuộc cãi nhau được phát một cặp đèn có vùng sáng rời nhau, và ta lại dùng nửa khoảng cách.

| Điểm $y$ của sợi dây | Nửa khoảng cách tới $1{,}2$ | Đèn của $y$ chiếu | Đèn của $x$ chiếu |
|---|---|---|---|
| $0$ | $0{,}6$ | từ $-0{,}6$ đến $0{,}6$ | từ $0{,}6$ đến $1{,}8$ |
| $0{,}75$ | $0{,}225$ | từ $0{,}525$ đến $0{,}975$ | từ $0{,}975$ đến $1{,}425$ |
| $1$ | $0{,}1$ | từ $0{,}9$ đến $1{,}1$ | từ $1{,}1$ đến $1{,}3$ |

Có vô số điểm $y$, vậy là có vô số cuộc cãi nhau. Nhưng đèn của các điểm $y$ là những tập mở phủ kín sợi dây, mà sợi dây thì compact. Vài ngọn là đủ, và ở đây chính ba ngọn trong bảng đã phủ kín. Bây giờ nhìn cột cuối. Ngọn nhỏ nhất trong ba ngọn của $x$ chiếu từ $1{,}1$ đến $1{,}3$. Vùng sáng này nằm trong hai vùng kia, nên không gặp ngọn nào trong ba ngọn đang phủ kín $K$. Đó là khoảng trống quanh $x$. Điểm nào ở ngoài cũng có khoảng trống như thế, vậy phía ngoài là tập mở, còn $K$ là tập đóng.

![Hình 5. Ba ngọn đèn phủ kín sợi dây. Ngọn nhỏ nhất của x không gặp ngọn nào trong đó, nên cũng không chạm vào sợi dây.](figs/05-vi.svg)

Nếu sợi dây không compact thì lý lẽ gãy ở hai chữ "nhỏ nhất". Hãy lấy sợi dây đã mất đầu mút $0$ và cho $x$ ngồi vào đúng chỗ khuyết ấy, sát ngay ngoài sợi dây. Cuộc cãi nhau với điểm $\frac1{10}$ để lại cho $x$ ngọn đèn chiếu xa $\frac1{20}$, cuộc cãi nhau với điểm $\frac1{100}$ để lại ngọn đèn chiếu xa $\frac1{200}$. Trong vài ngọn đèn thì phải có một ngọn nhỏ nhất. Còn trong tất cả những ngọn này thì ngọn nào cũng có ngọn khác nhỏ hơn, và rốt cuộc chẳng còn vùng sáng nào nằm gọn trong tất cả.

Còn nếu thế giới không phải Hausdorff thì ngay từ đầu đã không có những cặp đèn như vậy. Trong phòng hai, phần $\{a\}$ compact, vì chỉ có một điểm. Phần này không đóng, vì phía ngoài là $\{b\}$, mà trong tủ không có đèn $\{b\}$. Vậy đóng và compact không phải là một, và mỗi định lý trong hai định lý trên có điều kiện riêng.

## Những tấm thảm đi ngược

Một cỗ máy nhận điểm của thế giới này và cho ra điểm của thế giới kia. Máy là **liên tục** nếu xê dịch điểm một chút thì kết quả cũng chỉ thay đổi một chút. Vậy khi kết quả nằm trong một tập mở, ta xê dịch điểm một chút mà kết quả vẫn nằm trong đó. Nói cách khác, những điểm mà máy đưa vào một tập mở cũng hợp thành một tập mở. Tập mở mang ngược lại được. Bây giờ hãy cho một thế giới compact $X$ vào máy. Khách mang thảm đến phủ những gì máy cho ra. Ông Bernard đưa từng tấm đi ngược qua máy rồi trải lên $X$. Ở đó vài tấm là đủ, và chính vài tấm ấy cũng đủ ở phía bên kia. **Máy liên tục làm ra cái gì từ một thế giới compact thì cái đó cũng compact.**

![Hình 6. Bốn tấm thảm ở bên trái phủ kín những gì máy cho ra. Ở dưới, mỗi mảnh mang số của tấm thảm mình, và có tấm đi ngược về thành hai mảnh. Ở cả hai phía chỉ cần tấm 1 và tấm 2.](figs/06-vi.svg)

Giả sử ở mỗi chỗ của sợi dây, máy cho một con số, chẳng hạn nhiệt độ. Các con số ấy hợp thành một phần compact của đường thẳng. Hãy trải lên đó những tấm thảm từ $-1$ đến $1$, từ $-2$ đến $2$, cứ thế mãi. Vài tấm là đủ, nên không số nào vượt ra ngoài tấm lớn nhất trong vài tấm ấy. Vậy các số không chạy ra xa mãi. Đường thẳng không có chỗ khuyết, nên có đúng một độ cao mà các số vươn tới. Độ cao ấy có phải là một trong các số không? Nếu không thì độ cao ấy nằm ở ngoài, thế mà gần bao nhiêu cũng vẫn có các số ở bên. Nhưng phần này đóng, nên điểm nào ở ngoài cũng có khoảng trống quanh mình. Vậy độ cao ấy chính là một trong các số, và trên sợi dây có một chỗ ấm nhất. Để biết chắc như thế, không ai phải đi đo ở vô số chỗ. Sợi dây đã mất đầu mút $0$ thì không được may như thế. Trên đó, máy $\frac1x$ cho ra $10$, $100$, $1000$, và không có số nào cao nhất.

## Chiếc vòng không chịu mở ra

Cuối cùng ông Bernard uốn một sợi dây thành chiếc vòng. Đó là sợi dây còn đầu mút $0$ nhưng đã mất đầu mút $1$. Mỗi điểm của vòng đến từ đúng một điểm của dây, và việc uốn là liên tục. Vậy mà dây và vòng vẫn là hai thế giới khác nhau. Trên vòng, chỗ $0{,}99$ ở sát ngay chỗ $0$, còn trên dây thì hai chỗ ấy ở hai đầu. Muốn quay về, phải xé vòng ra.

Sợi dây đủ hai đầu cũng uốn được thành vòng. Vậy chiếc vòng được làm ra từ một thế giới compact, và chính vì thế mà chiếc vòng đồng xếp được vào vali. Nhưng bây giờ $0$ và $1$ rơi vào cùng một điểm, chẳng ai nói được điểm ấy đến từ đầu nào. Ông Bernard bèn đặt sợi dây đủ hai đầu lên bàn thành hình chữ S, không chỗ nào chạm vào chỗ nào. Mỗi điểm của chữ S đến từ đúng một điểm của dây, và đường về chỉ việc kéo thẳng chữ S ra. Có thể kiểm tra bằng tay rằng đường về là liên tục, nhưng đã có một định lý làm thay ta: **nếu một máy liên tục đưa một thế giới compact sang một thế giới Hausdorff, mỗi điểm bên kia đến từ đúng một điểm bên này, thì đường về cũng liên tục.** Đối với người làm tô pô, hai thế giới khi ấy là một. Ta nói chúng **đồng phôi**.

Muốn biết vì sao, ta dùng lại đủ mọi thứ đã có trong tối nay. Với đường về thì thảm nằm trên sợi dây và phải mang sang chữ S. Ta cần thấy rằng một tập mở của dây sang đó vẫn là tập mở của chữ S. Vì máy ghép từng điểm với từng điểm, không sót điểm nào, nên phần ở ngoài tập ấy sang bên kia cũng thành phần ở ngoài. Vậy chỉ cần thấy rằng phần đóng của dây trở thành phần đóng của chữ S. Hãy lấy một phần đóng của thế giới compact. Phần này compact, nhờ tấm thảm ông Bernard tự mang đến. Cái mà máy làm ra từ phần này cũng compact, vì thảm đi ngược được. Và một phần compact của thế giới Hausdorff thì đóng, nhờ ngọn đèn nhỏ nhất.

| Đưa vào máy | Máy cho ra | Thế giới đưa vào có compact? | Thế giới nhận được có Hausdorff? | Đường về liên tục? |
|---|---|---|---|---|
| dây còn một đầu | chiếc vòng | không | có | không, vòng bị xé |
| dây đủ hai đầu | chữ S | có | có | có |
| phòng một, hai ghế | phòng hai | có | không | không, $\{b\}$ mở trong phòng một mà không mở trong phòng hai |

![Hình 7. Ở trên, dây còn một đầu được uốn thành vòng, và đường về xé vòng ra. Ở dưới, dây đủ hai đầu thành chữ S, và đường về chỉ việc kéo thẳng ra.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ hai ngọn đèn đến một đường về không cần kiểm tra.](figs/08-vi.svg)

Trong một thế giới vừa compact vừa Hausdorff, phần đóng nào cũng xếp được vào vali, phần nào xếp được cũng đóng, và chỉ cần biết chiều đi của một cỗ máy là yên tâm về chiều quay lại.

::: {.verse}
**Chúc phòng đọc ngủ ngon**

| Đèn ai người ấy thắp lên,
| Hai vầng sáng ở hai bên rạch ròi.
| Truyện ma đọc đến hết rồi,
| Bánh vừa chín tới, xin mời nếm chung.
| Đèn mà nhiều đến vô cùng,
| Ngọn nào cũng chứa ngọn trong, nhỏ dần.
| Vài đèn thôi, chẳng phân vân:
| Ngọn con nhất cũng đủ phần cho ta.
:::

Đến lúc này đã xếp được sợi dây đủ hai đầu, cả chiếc vòng đồng cũng xếp được. Bà khách đọc sách nấu ăn đứng dậy, ngắm bức tường lớn của phòng đọc, rộng bằng một sợi dây và cao cũng bằng một sợi dây, rồi hỏi mang cả bức tường ấy về nhà thì hết bao nhiêu tiền. Có thể xếp cả một bức tường vào vali không?

## Bí mật toán học

> **Hausdorff.** Không gian $X$ là Hausdorff nếu với hai điểm khác nhau $x$ và $y$ bất kỳ, có các tập mở $U$ và $V$ sao cho $x\in U$, $y\in V$ và $U\cap V=\varnothing$. Trong không gian Hausdorff, mỗi dãy có nhiều nhất một giới hạn.
>
> **Đóng và compact.** Tập con đóng của một không gian compact thì compact. Tập con compact của một không gian Hausdorff thì đóng.
>
> **Ảnh.** Nếu $X$ compact và $f:X\to Y$ liên tục thì $f(X)$ compact. Nếu các giá trị là số thực và $X$ khác rỗng thì $f$ có giá trị lớn nhất và giá trị nhỏ nhất.
>
> **Đường về.** Một song ánh liên tục từ không gian compact đến không gian Hausdorff là phép đồng phôi.

$U\cap V$ là phần chung của hai tập, còn $\varnothing$ là tập rỗng. Với một song ánh, mỗi điểm của $Y$ là ảnh của đúng một điểm của $X$. Chiếc ghế dài của hai anh em sinh đôi có tên là đường thẳng có hai gốc.

## Sổ tay của Alice

| Ý | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hausdorff | Hai ngọn đèn có vùng sáng không gặp nhau | Chắc rằng một dãy có nhiều nhất một giới hạn |
| Đường thẳng có hai gốc | Một con mọt, hai lần đền | Nhớ rằng khác nhau chưa chắc đã tách được |
| Đóng trong compact | Tấm thảm góp thêm rồi lại lấy về | Xếp từng phần của một thế giới đã xếp được |
| Compact trong Hausdorff | Ngọn nhỏ nhất trong vài ngọn đèn | Tìm ra khoảng trống ở phía ngoài |
| Ảnh liên tục | Thảm đi ngược | Biết rằng có giá trị cao nhất |
| Đường về | Chữ S được kéo thẳng ra | Chỉ cần xét một chiều thay vì hai |

## Thử nghĩ xem

1. Một phòng có ba ghế $a,b,c$ và các ngọn đèn: đèn rỗng, $\{a\}$, $\{b,c\}$, $\{a,b,c\}$. Phòng này có phải Hausdorff không?
2. Trong cuộc cãi nhau với sợi dây $[0,1]$, bây giờ độc giả $x$ ngồi ở $1{,}5$. Nếu mỗi ngọn đèn chiếu xa bằng nửa khoảng cách, thì đèn của $y=0$ và của $y=1$ có đủ phủ kín sợi dây không? Nếu chưa, hãy thêm một ngọn.
3. Một máy liên tục nhận các điểm của chiếc vòng và cho ra những con số. Có thể nào kết quả là đúng tất cả các số giữa $0$ và $1$, không kể $0$ và $1$?

::: {.answers}
**Lời giải.** 1. Không. Đèn nào chiếu tới $b$ cũng chiếu tới $c$. Độc giả $a$ thì được yên, nhưng điều kiện Hausdorff phải đúng với từng cặp. 2. Chưa đủ. Đèn của $0$ chiếu xa $0{,}75$ nên chiếu các chỗ tới $0{,}75$, đèn của $1$ chiếu xa $0{,}25$ nên bắt đầu từ $0{,}75$. Chính điểm $0{,}75$ thì tối. Thêm đèn của $y=0{,}7$, chiếu xa $0{,}4$, là điểm ấy sáng. 3. Không thể. Chiếc vòng compact, nên các kết quả hợp thành một tập compact, mà $(0,1)$ thì không compact.
:::

## Ghi chú lịch sử

**Nhà toán học có vở kịch ăn khách.** Felix Hausdorff sinh năm 1868, từng muốn làm nhà soạn nhạc nhưng bị cha mẹ khuyên can. Hồi còn là giảng viên trẻ ở Leipzig, ông chơi chủ yếu với các nhà văn và nghệ sĩ. Dưới bút danh Paul Mongré, ông cho in tác phẩm văn học và triết học, rồi năm 1904 in một vở hài kịch. Năm 1912 vở ấy được diễn và rất thành công. Hai năm sau, ông ra cuốn "Grundzüge der Mengenlehre", trong đó ông xây dựng một lý thuyết về các không gian tô pô. Tháng 1 năm 1942, ông cùng vợ và em gái của vợ, đều là người gốc Do Thái, nhận tin mình sắp bị giam giữ. Cả ba tự kết thúc đời mình vào ngày 26 tháng 1.

*Nguồn: J J O'Connor và E F Robertson, "Felix Hausdorff", MacTutor History of Mathematics Archive.*
