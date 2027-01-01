---
title: Kiện hàng cuối chỉ có một con số
form: 2
quote: "Giống như thật. Nhìn là biết ngay con mèo vừa bị ai kéo."
by: "Bác gác kho, trước bức vẽ Euclid"
---

Vị khách đầu tiên của cỗ máy ép lớn là một bức vẽ Euclid. Lúc đưa vào, đó là một con mèo nhỏ nhắn, ngay ngắn trên giấy kẻ ô. Lúc ra, nó đã to tướng, lại chúi về phía trước như đang chạy cho kịp chuyến tàu. Còn Euclid thật thì ngồi ngay cạnh máy. Nó nhìn bức vẽ một lúc lâu, rồi liếm chân, rửa một bên tai.

Đến thứ Tư thì việc kiểm kê tới lượt cỗ máy này. Nó biến tấm nhỏ thành tấm to, và trong sổ phải ghi rõ to bao nhiêu. Bác gác kho chỉ biết một cách. Từ mùa xuân đến giờ, tấm nào bác cũng đo trước khi đưa vào, khi nó ra lại đo lần nữa. Tất cả có $212$ tấm, chép thành hai cột, và hôm nay hai người phải đo lại hết.

Oliver đọc bốn dòng đầu rồi đặt viên phấn xuống. Cậu bảo chỉ đo một tấm là đủ. Bác gác kho nhìn $212$ dòng của mình và hỏi: một tấm thì làm sao biết được chuyện gì xảy ra với mọi tấm khác? Lại còn với một con mèo nữa?

![Hình 1. Bức vẽ trước và sau khi qua máy ép. Ô giấy nào cũng biến thành cùng một tấm xiên.](figs/01-vi.svg)

## Bốn dòng trong sổ

Trong máy ép có một tấm biển, $\begin{pmatrix}2&1\\1&3\end{pmatrix}$. Cạnh $(x,y)$ đi vào thì đi ra thành $(2x+y,\ x+3y)$. Vậy cạnh $e_1=(1,0)$ thành $(2,1)$, còn $e_2=(0,1)$ thành $(1,3)$. Đó là hai cột của tấm biển. Đó cũng là hai cạnh của tấm đồng hôm thứ Hai, có diện tích có dấu bằng $5$. Hóa ra tấm đồng ấy cũng từ máy này mà ra. Hôm thứ Hai, các cạnh là hàng của bảng, bây giờ chúng là cột. Với định thức thì điều đó không quan trọng: đổi hàng thành cột, con số vẫn giữ nguyên.

Một tấm đi vào bằng hai cạnh, và cả hai cạnh đều qua tấm biển. Đây là bốn dòng Oliver đã đọc. Các diện tích đều tính theo quy tắc trong bìa sổ.

| Hai cạnh lúc vào | Diện tích | Hai cạnh lúc ra | Diện tích |
|---|---:|---|---:|
| $(1,0)$ và $(0,1)$ | 1 | $(2,1)$ và $(1,3)$ | 5 |
| $(2,0)$ và $(0,1)$ | 2 | $(4,2)$ và $(1,3)$ | 10 |
| $(3,0)$ và $(1,2)$ | 6 | $(6,3)$ và $(4,7)$ | 30 |
| $(0,2)$ và $(1,1)$ | −2 | $(2,6)$ và $(3,4)$ | −10 |

Các cạnh thay đổi mỗi cạnh một khác. Cạnh $(1,0)$ dài ra hơn hai lần một chút, còn $(0,1)$ dài ra hơn ba lần. Thế nhưng tấm nào cũng to lên đúng năm lần, xiên kiểu gì cũng vậy, và dấu thì vẫn giữ nguyên.

![Hình 2. Bốn tấm trong sổ, trước và sau khi qua máy. Hình dạng chẳng tấm nào giống tấm nào, nhưng diện tích nào cũng được nhân với 5.](figs/02-vi.svg)

::: {.verse}
**Hai trăm mười hai dòng**

| Xuân về bác đã ngồi đo,
| Hè sang vẫn một quyển to chép dày.
| Vào hai, ra đúng mười đây,
| Một vào thì được năm ngay, chép liền.
| Bốn dòng đều đúng, tạm yên,
| Còn dòng chín chục, phải biên thế nào?
| Gấp năm, gấp sáu, hay bao?
| Chưa đo thì biết làm sao bây giờ?
:::

## Vì sao một tấm là đủ

Có đủ $212$ dòng cũng chưa biết vì sao nhất định phải thế. Lý do nằm ở ngăn cuối cùng của cái kệ hôm qua. Trong mặt phẳng, chọn hai trong hai cạnh thì chỉ có một cách. Vì thế nhãn của mỗi tấm chỉ là một con số: tấm nào cũng bằng số ấy nhân với $e_1\wedge e_2$.

Gọi máy ép là $T$. Từ hai cạnh $u$ và $v$, nó làm ra tấm $Tu\wedge Tv$, và đây lại là một quy tắc nhận hai cạnh. Quy tắc này công bằng với từng cạnh, vì máy ép là ánh xạ tuyến tính và tích ngoài thì công bằng. Nếu đưa vào hai cạnh bằng nhau thì ra cũng hai cạnh bằng nhau, và tích ngoài là $0$. Vậy quy tắc ấy thay phiên, mà từ thứ Ba ta đã biết điều đó có nghĩa gì: nó chỉ cần đọc nhãn, và đọc theo cách tuyến tính. Nhãn là một con số, mà một quy tắc tuyến tính nhận một số rồi cho ra một số thì chỉ có thể làm phép nhân. Nhân với mấy? Hỏi một viên gạch là biết.

$$Te_1\wedge Te_2=(2e_1+e_2)\wedge(e_1+3e_2)=(6-1)\,e_1\wedge e_2=5\,e_1\wedge e_2$$

Vậy tấm mang nhãn $6$ thành $6\cdot5=30$, còn tấm ở dòng chín mươi thì trước là bao nhiêu, sau sẽ gấp năm bấy nhiêu. Số nhân ấy là **định thức** của máy ép, $\det T=5$. Ở Chương 7 của A1, định thức là một con số tính ra từ một bảng số. Ở đây, đó là việc máy làm: số mà $T$ nhân vào kiện hàng cuối, kiện dùng đến tất cả các cạnh.

Còn con mèo, vốn chẳng có cạnh nào, thì sao? Ta lát kín con mèo bằng những viên gạch nhỏ, và viên nào cũng to lên năm lần. Gạch càng nhỏ thì càng khít với đôi tai. Phần viền có sai lệch gì không? Ở đây ta tạm tin là không. Muốn chứng minh phải học đến tích phân. Vậy con mèo mới có diện tích gấp năm lần con mèo cũ.

Con số này cũng không phụ thuộc vào người lát sàn. Giả sử có người lát bằng gạch xiên, hai cạnh là $(1,1)$ và $(0,1)$. Tính theo gạch này thì tấm biển của máy có các số khác, vì $T(1,1)=(3,4)=3\,(1,1)+1\,(0,1)$ và $T(0,1)=(1,3)=1\,(1,1)+2\,(0,1)$. Nó là $\begin{pmatrix}3&1\\1&2\end{pmatrix}$, và $3\cdot2-1\cdot1$ vẫn là $5$. Ta tính với viên gạch $e_1\wedge e_2$ vì tính như thế dễ nhất. Nhưng điều ta hỏi là tấm ra to gấp mấy lần tấm vào, và hỏi viên gạch nào cũng được cùng một câu trả lời.

## Hai máy ép nối nhau

Phía sau máy thứ nhất còn một máy cũ hơn, gọi là $S$, có tấm biển $\begin{pmatrix}0&1\\2&0\end{pmatrix}$. Viên gạch vào đó thì thành tấm có hai cạnh $(0,2)$ và $(1,0)$, diện tích có dấu là $0\cdot0-2\cdot1=-2$. Vậy máy này làm mọi diện tích to gấp đôi và lật mặt tấm lại. Con mèo mà qua đây thì ra như soi gương.

Hai máy nối nhau, $T$ trước rồi $S$ sau, thì làm được gì? Máy đầu nhân kiện hàng với $5$, máy sau nhận được bao nhiêu lại nhân với $-2$.

$$\det(ST)=\det S\cdot\det T=-2\cdot5=-10$$

Có thể thử lại. Hai cạnh của viên gạch thành $(2,1)$ và $(1,3)$, rồi thành $(1,4)$ và $(3,2)$. Quy tắc trong bìa sổ cho $1\cdot2-4\cdot3=-10$. Đổi chỗ hai máy thì được một tấm biển khác, $\begin{pmatrix}2&2\\6&1\end{pmatrix}$, nhưng con số vẫn thế: $2-12=-10$. Đổi thứ tự thì tấm biển khác đi, còn số nhân thì không.

![Hình 3. Một viên gạch đi qua cả hai máy. Cạnh sau vẽ màu xanh lá. Diện tích lần lượt là 1, 5 và −10, và tấm cuối đã bị lật mặt.](figs/03-vi.svg)

Trong góc phòng có máy thứ ba, trùm bao tải. Tấm biển của nó là $\begin{pmatrix}1&2\\2&4\end{pmatrix}$. Hai cạnh của viên gạch ra thành $(1,2)$ và $(2,4)$, cùng nằm trên một đường thẳng, nên diện tích là $0$. Bác gác kho từng cho một chiếc áo gối vào đó, và từ bấy đến nay bác có một sợi dây rất dài. Máy như thế thì không có đường quay lại: cạnh $(2,-1)$ đi ra thành $(0,0)$, chẳng khác gì không đưa cạnh nào vào. Nhưng nếu số nhân khác $0$ thì không tấm nào bị ép bẹp, các cạnh độc lập vẫn độc lập, và có đường quay lại. Cỗ máy làm ngược lại $T$ phải đưa $5$ viên về một viên. Số nhân của nó là $\frac15$, vì cả hai máy gộp lại thì không thay đổi gì, tức là nhân với $1$.

| Máy | Số nhân | Một tấm qua máy sẽ | Đường quay lại |
|---|---:|---|---|
| $T$ | 5 | to gấp năm, không lật | nhân với $\frac15$ |
| $S$ | −2 | to gấp đôi, lật mặt | nhân với $-\frac12$ |
| $T$ rồi $S$ | −10 | to gấp mười, lật mặt | nhân với $-\frac1{10}$ |
| dưới bao tải | 0 | bẹp dí | không có |

Ngay cả Số Tám, cỗ máy ở tầng đáy của Xưởng, cũng xét được bằng cách này. Máy có tám mặt số, và các số trên đó làm thành một vector có tám số. Nếu mặt số $1$ đang chỉ $1$, các mặt khác đều chỉ $0$, thì sau một nhịp cả tám mặt đều chỉ $0$. Vậy máy biến cạnh này thành $0$, kiện hàng đủ tám cạnh nào qua máy cũng bị ép bẹp, và định thức của Số Tám bằng $0$.

::: {.verse}
**Giấy dán cạnh máy**

| Máy đầu nhân với năm,
| Máy sau nhân âm hai.
| Qua hết thì nhân mấy?
| Âm mười, không hề sai.
|
| Dấu âm là mặt lật,
| Số mười là độ to.
| Gặp số 0 ở giữa,
| Chẳng còn gì để đo.
:::

## Trước ngăn cuối một ngăn

Với kiện hàng không dùng hết các cạnh thì một con số chưa đủ. Trong không gian ba chiều có ba loại tấm, và máy ép có thể biến một loại thành pha trộn của cả ba. Vậy cần một bảng $3$ nhân $3$, mỗi loại đi vào ứng với một cột. Hãy lấy tấm biển

$$M=\begin{pmatrix}1&2&0\\3&1&2\\0&1&1\end{pmatrix}.$$

Tấm $13$ sẽ ra sao? Hai cạnh của nó thành cột thứ nhất và cột thứ ba, tức là $(1,3,0)$ và $(0,2,1)$, và ta cần nhãn của tấm mới này. Ở chỗ $12$, chỉ nhìn hai số đầu: $1\cdot2-3\cdot0=2$. Ở chỗ $13$ là $1\cdot1-0\cdot0=1$, và ở chỗ $23$ là $3\cdot1-0\cdot2=3$. Cứ thế, những định thức con cấp hai lấp đầy cả bảng.

| Ra \ Vào | tấm 12 | tấm 13 | tấm 23 |
|---|---:|---:|---:|
| 12 | −5 | 2 | 4 |
| 13 | 1 | 1 | 2 |
| 23 | 3 | 3 | −1 |

Đó là **ma trận các định thức con** cấp hai của $M$. Với cả ba cạnh cùng lúc thì lại chỉ có một con số, $\det M=-7$.

Ở đây cũng có thể đặt hai máy nối nhau. Tấm $u\wedge v$ qua $M$ thì thành $Mu\wedge Mv$. Sau đó nó qua máy $N$ thì thành $NMu\wedge NMv$. Máy có tấm biển $NM$ làm đúng việc ấy trong một lần. Vậy bảng định thức con của một tích bằng tích của hai bảng định thức con.

![Hình 4. Hai hàng và hai cột của tấm biển làm thành một chỗ trong bảng dành cho các tấm.](figs/04-vi.svg)

Nhãn giúp được cả khi một viên gạch từ mặt sàn lên không gian rồi lại về mặt sàn. Máy $B$ nâng nó lên, sau đó máy $A$ đặt nó xuống.

$$B=\begin{pmatrix}1&0\\1&1\\0&2\end{pmatrix},\qquad A=\begin{pmatrix}1&2&0\\0&1&3\end{pmatrix}$$

Qua $B$, viên gạch có hai cạnh $(1,1,0)$ và $(0,1,2)$. Là một tấm trong không gian, nó có nhãn $1,2,2$.

Trên sàn chỉ có một loại tấm, nên bảng dành cho các tấm của $A$ chỉ có một hàng. Ba chỗ của hàng ấy là $1\cdot1-2\cdot0=1$, $1\cdot3-0\cdot0=3$ và $2\cdot3-0\cdot1=6$. Ba số này ta đã gặp hôm thứ Ba: đó là nhãn của hai hàng của $A$. Lấy một hàng nhân với một cột thì được số nhân của cả chuyến đi.

$$1\cdot1+3\cdot2+6\cdot2=19.$$

Nhân hai tấm biển với nhau cũng ra như vậy: $AB=\begin{pmatrix}3&2\\1&7\end{pmatrix}$, và $21-2$ đúng là $19$. Theo thứ tự ngược lại thì $A$ ép bẹp một chiếc hộp trong không gian xuống sàn trước, rồi $B$ mới nâng phần còn lại lên. Số nhân lần này là $0$, vì ba cạnh nằm trên sàn thì phụ thuộc tuyến tính.

![Hình 5. Một viên gạch từ mặt sàn lên không gian rồi trở về. Hai mặt sàn vẽ cùng một tỉ lệ. Nhãn nhân với nhãn cho số nhân 19.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ 212 dòng đến một con số.](figs/06-vi.svg)

Nghe vậy mà bác gác kho vẫn bình thản. Bác nhờ đo lại viên gạch đầu tiên một lần nữa, viết số $5$ lên một tấm nhãn rồi buộc vào máy ép. Cuốn sổ có $212$ dòng cũng không mất đi đâu. Chiếc bàn dài trong phòng bưu kiện có một chân bị ngắn, và từ hôm đó bàn hết cập kênh.

Thứ Năm, trên bàn ấy có hai tờ đơn cùng đặt một kiện hàng. Kiện này phải có ba cạnh. Tờ thứ nhất dặn lấy một tấm bọc ngoài một cạnh, tờ kia dặn lấy một cạnh bọc ngoài một tấm. Hai cạnh đổi chỗ thì dấu đổi. Vậy hai kiện này khác nhau, hay chỉ là một?

## Bí mật toán học

> **Máy ép và các kiện hàng:** mỗi ánh xạ tuyến tính $T$ trên $V$ cho một ánh xạ tuyến tính $\Lambda^kT$ trên $\Lambda^kV$ với $\Lambda^kT(v_1\wedge\cdots\wedge v_k)=Tv_1\wedge\cdots\wedge Tv_k$. Với hai ánh xạ nối nhau, $\Lambda^k(ST)=\Lambda^kS\,\Lambda^kT$.
>
> **Định thức:** nếu $V$ có số chiều $n$ thì $\Lambda^nV$ có số chiều $1$, và $\Lambda^nT$ là phép nhân với một số. Số ấy là $\det T$. Nó không cần đến cơ sở nào, và là định thức của ma trận của $T$ trong mọi cơ sở.
>
> **Từ đó suy ra:** $\det(ST)=\det S\,\det T$, và $T$ khả nghịch khi và chỉ khi $\det T\neq0$.
>
> **Ma trận các định thức con:** ma trận của $\Lambda^kT$ có ở mỗi chỗ một định thức con, lấy từ $k$ hàng và $k$ cột của ma trận của $T$.
>
> **Đi qua phòng rộng hơn:** nếu $A$ có $k$ hàng và $B$ có $k$ cột thì $\det(AB)$ là tổng các tích giữa định thức con cấp $k$ của $A$ và của $B$, mỗi cách chọn $k$ chỗ ở giữa cho một tích.

Những điều này đúng trên mọi trường, với số chiều hữu hạn. Quy tắc cuối cùng là công thức Cauchy và Binet. Nếu căn phòng ở giữa có ít hơn $k$ chiều thì chẳng có gì để chọn, và định thức bằng $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\det T$ | Máy ép mang nhãn có một con số | Biết diện tích của mọi tấm đi ra |
| Không cần cơ sở | Lát gạch xiên vẫn ra 5 | Con số là của ánh xạ |
| $\det(ST)$ | Hai máy ép nối nhau | Nhân hai số thay cho nhân hai tấm biển |
| $\det T=0$ | Chiếc áo gối thành sợi dây | Biết là không có đường quay lại |
| Ma trận các định thức con | Bảng dành cho cả tấm | Theo dõi các tấm khi có nhiều loại |

## Thử nghĩ xem

1. Máy ép $T(x,y)=(x+y,\ 2y)$ nhận một viên gạch. Tấm đi ra có hai cạnh nào, và $\det T$ bằng mấy?
2. Một máy nhân mọi cạnh trong không gian ba chiều với $2$. Nó làm gì với một diện tích, và định thức của nó là bao nhiêu?
3. Với máy $P$, qua hai lần cũng như qua một lần, tức là $PP=P$. Khi đó $\det P$ có thể là những số nào? Hãy nghĩ đến một cái bóng trên sàn.

::: {.answers}
**Lời giải.** 1. $Te_1=(1,0)$ và $Te_2=(1,2)$, nên $\det T=1\cdot2-0\cdot1=2$. 2. Tấm có hai cạnh nên diện tích được nhân với $4$. Hộp có ba cạnh nên $\det=8$. Bảng dành cho các tấm bằng $4$ lần ma trận đơn vị. 3. Đặt $d=\det P$ thì $d\cdot d=d$, nên $d$ bằng $0$ hoặc $1$. Cái bóng thì bẹp, số của nó là $0$. Với số $1$ thì có đường quay lại. Quay lại một lần ở cả hai vế của $PP=P$: vế trái còn $P$, vế phải thì như chưa làm gì. Vậy số $1$ chỉ thuộc về máy không làm gì cả.
:::

## Ghi chú lịch sử

**Nêu tính chất, không nêu cách tính.** Suốt một thời gian dài, định thức là một tổng gồm các tích có dấu, và người ta học cách viết tổng ấy ra. Trong các bài giảng của mình, Karl Weierstrass dùng một cách khác, một định nghĩa bằng tiên đề. Nghĩa là nêu ra những tính chất mà con số ấy phải có, chứ không nêu cách tính. Định nghĩa này được in năm 1903 trong một bài về lý thuyết định thức, sau khi ông mất. Cũng năm đó, các bài giảng của Kronecker về định thức ra mắt, cũng sau khi tác giả qua đời. Theo các nhà viết sử, với hai ấn phẩm ấy, lý thuyết định thức hiện đại đã thành hình.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Matrices and determinants", MacTutor.*

**Một thể tích chưa biết tên mình.** Năm 1773, Joseph-Louis Lagrange viết một bài về cơ học. Trong đó ông tính thể tích của tứ diện có một đỉnh ở $(0,0,0)$ theo tọa độ của ba đỉnh kia. Thể tích ấy bằng một phần sáu chiếc hộp có cùng ba cạnh, nên công thức của ông chính là một định thức cấp ba, và đó là lần đầu tiên định thức xuất hiện với nghĩa thể tích. Bản thân Lagrange không thấy mối liên hệ nào giữa công thức này với công trình của Laplace và Vandermonde, những người nghiên cứu định thức trong cùng những năm ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Matrices and determinants", MacTutor.*
