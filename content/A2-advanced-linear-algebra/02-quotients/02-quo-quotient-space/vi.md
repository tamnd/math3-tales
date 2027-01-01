---
title: Cộng hai cái bóng
form: 2
quote: "Việc này không cần đến cưa. Đề nghị đem trả cưa."
by: "Mảnh giấy dán ở cửa kho dụng cụ, thứ ba"
---

Hai người cùng làm theo một lời dặn, chẳng ai làm sai, vậy mà cuối cùng đứng xa nhau tới mức phải gọi to mới nghe thấy.

Chuyện này xảy ra với Oliver và cô bé Alice vào hôm thứ ba, trong gian lò hơi của Xưởng Tối. Ở đó có ngọn đèn rọi bóng mọi vật lên một tấm mành, nan nào cũng đánh số, và bà Gessolk đốt lò ngồi đọc những cái bóng ấy. Bà đưa cho hai bạn hai mảnh giấy. Mảnh thứ nhất ghi "một quãng đường tới nan 1", mảnh kia ghi "một quãng đường tới nan 4". Hai bạn phải đi hết quãng này rồi đi tiếp quãng kia, bắt đầu từ chiếc đinh đồng trên sàn, xong thì báo cho bà số nan của chỗ dừng chân.

Mỗi quãng đều tính như thể xuất phát từ chiếc đinh: "một quãng đường tới nan 4" là quãng mà ai bắt đầu từ đinh thì sẽ dừng ở nan 4. Ai đang đứng ở chỗ khác thì cứ từ đó bước đúng những bước ấy.

Quãng đường tới nan 1 có thể kết thúc ở rất nhiều chỗ, vì mỗi nan nhận ánh sáng của cả một đường thẳng trên sàn. Thế là mỗi người chọn một chỗ, và hai người chọn hai chỗ khác nhau. Như vậy thì có còn một câu trả lời chung không?

## Hai lối đi, hai chỗ dừng

Oliver thích đi ngắn. Cậu đi $(1,1)$, nghĩa là một bước ra xa tấm mành và một bước dọc theo mành, rồi từ đó đi tiếp $(0,2)$. Alice thì thong thả. Cô đi $(3,2)$ rồi đi $(4,4)$. Chỗ $(x,y)$ có số nan là $2y-x$, vì ánh sáng chạy theo hướng $(2,1)$, nên cả hai đều tự soát được mảnh giấy của mình. Và bây giờ hai bạn đứng giữa làn hơi nước mà gọi nhau.

![Hình 1. Sàn nhà nhìn từ trên xuống, tấm mành ở bên trái. Lối đi của Oliver màu xanh, của Alice màu cam. Hai chỗ dừng cùng nằm trên đường màu đen, và ánh sáng của đường này tới nan 5.](figs/01-vi.svg)

| Ai | Quãng tới nan 1 | Quãng tới nan 4 | Chỗ dừng | $2y-x$ |
|---|---|---|---|---:|
| Oliver | $(1,1)$ | $(0,2)$ | $(1,3)$ | $6-1=5$ |
| Alice | $(3,2)$ | $(4,4)$ | $(7,6)$ | $12-7=5$ |

Oliver đi cả thảy 4 bước, Alice đi 13 bước. Hai người cách nhau sáu bước theo chiều này, ba bước theo chiều kia, mà lại chung một nan. Bà Gessolk ghi số 5 vào sổ, không lấy gì làm lạ.

Lý do nằm ở các hiệu. Quãng thứ nhất của Alice hơn quãng của Oliver đúng $(2,1)$. Quãng thứ hai của cô hơn $(4,2)$. Tới cuối đường, cô hơn cậu bằng tổng của hai phần ấy:

$$(2,1)+(4,2)=(6,3)=3\,(2,1)$$

Phần nào cũng nằm dọc theo ánh sáng, nên tổng cũng nằm dọc theo ánh sáng. Tập hợp tất cả những hiệu như thế ta đã đặt tên là $W$, đường thẳng gồm mọi bội của $(2,1)$. Tấm mành không cho thấy chúng, mà vì $W$ là không gian con nên cộng hai phần tử của $W$ thì vẫn được một phần tử của $W$.

![Hình 2. Phần Alice đi hơn Oliver: đầu tiên là (2, 1), rồi tới (4, 2), gộp lại là (6, 3). Tất cả đều nằm trong W.](figs/02-vi.svg)

## Quy tắc cho những đường thẳng

Tập hợp mọi chỗ có chung một bóng là một **lớp kề**, viết là $v+W$: xuất phát từ $v$ rồi cộng thêm mọi thứ trong $W$. Hai mảnh giấy đã hỏi tổng của hai lớp kề, và hai người đi bộ đã tìm ra quy tắc. Lấy trên mỗi đường một điểm, cộng hai điểm lại, rồi lấy đường thẳng đi qua kết quả:

$$(u+W)+(v+W)=(u+v)+W$$

Co giãn cũng làm như thế: $c\,(v+W)=cv+W$. Ba lần quãng đầu của Oliver là $(3,3)$, ba lần quãng đầu của Alice là $(9,6)$, và cả hai đều ở nan $3$.

Nhưng hãy nhìn quy tắc này với một chút nghi ngờ. Vế trái là hai đường thẳng. Vế phải lại cần hai điểm $u$ và $v$, mà hai điểm ấy là do ai đó chọn. Một quy tắc kiểu này được gọi là **xác định đúng đắn** nếu chọn cách nào cũng ra cùng một kết quả. Lần nào gặp cũng phải kiểm tra. Ta kiểm tra cho mọi vector cùng một lúc. Nếu $u'$ và $v'$ là hai điểm khác của chính hai đường ấy thì $u'=u+w$ và $v'=v+w'$, với $w$ và $w'$ thuộc $W$. Vậy

$$u'+v'=(u+v)+(w+w'),\qquad cu'=cu+cw$$

và vì $w+w'$ cùng $cw$ đều thuộc $W$, các kết quả mới vẫn nằm trên đường cũ.

## Một quy tắc bị hỏng

Oliver bèn nghĩ: đã làm được với điểm thì việc gì cũng làm được với đường thẳng. Cậu đề nghị phép tráo: đổi chỗ hai con số của một quãng đường. Cậu thử với nan 1, dùng điểm của mình, và lại được $(1,1)$, tức nan 1. Alice thử với $(3,2)$ thì được $(2,3)$, tức nan $6-2=4$.

![Hình 3. Phép tráo hai con số. Trước khi tráo, hai điểm nằm trên một đường. Sau khi tráo, chúng nằm trên hai đường.](figs/03-vi.svg)

Vậy tráo nan 1 thì được nan mấy? Không có câu trả lời, vì mỗi người làm ra một kết quả. Muốn thấy hỏng ở đâu, ta cho phép tráo tác động lên chính hướng của ánh sáng. Nó biến $(2,1)$ thành $(1,2)$, mà bước này không thuộc $W$. Khác biệt mà ta đã hẹn nhau bỏ qua nay lại hiện ra trước mắt mọi người.

Trong bảng dưới đây, hai người đứng cách nhau $(2,1)$ và cùng làm theo một quy tắc. Làm xong, họ cách nhau bao nhiêu?

| Quy tắc cho điểm | Hiệu $(2,1)$ trở thành gì | Dùng được cho đường thẳng không |
|---|---|---|
| cộng thêm cùng một quãng vào mọi điểm | vẫn là $(2,1)$, thuộc $W$ | được |
| kéo giãn $3$ lần | $(6,3)$, thuộc $W$ | được |
| tráo hai con số | $(1,2)$, không thuộc $W$ | không |

Quy tắc đầu không tuyến tính, vì nó dời cả chiếc đinh. Hai quy tắc sau thì tuyến tính, và với một quy tắc tuyến tính $T$ chỉ cần hỏi một câu: $T$ có đưa cả $W$ vào trong $W$ không? Nếu $T$ đưa cả $W$ vào trong $W$, thì $T(u+w)=T(u)+T(w)$ nằm trên đường thẳng của $T(u)$, với mọi $w$ thuộc $W$. Còn nếu $T$ đưa một $w$ nào đó ra khỏi $W$, thì chiếc đinh và $w$ nằm chung một đường, mà kết quả của chúng thì không.

::: {.verse}
**Hai người đi bộ**

| Oliver bốn bước,
| Alice bước mười ba.
| Gọi nhau trong hơi nước:
| "Cậu đứng đâu mà xa!"
|
| Bà Gessolk sau mành
| Trỏ nan năm: "Nhìn này!
| Một vệt sáng chạy nhanh
| Qua hai cháu, tới đây."
:::

## Không gian có vector là những đường thẳng

Bây giờ ta có những thứ cộng được và co giãn được. Ở Chương 1 của cuốn sách này, những thứ có hai phép toán ấy làm thành một không gian vector nếu mười điều luật đều đúng. Với các đường thẳng của chúng ta thì mười điều ấy cũng đúng. Tổng của hai đường lại là một đường, bội của một đường cũng vậy. Những điều luật còn lại thì truyền từ điểm sang đường. Chẳng hạn với điểm ta có $u+v=v+u$, nên $(u+W)+(v+W)$ và $(v+W)+(u+W)$ là đường thẳng đi qua cùng một điểm.

Không gian gồm mọi lớp kề của $W$ gọi là **không gian thương** của $V$ theo $W$. Người ta viết $V/W$ và đọc là "$V$ theo $W$". Ở đây $V$ là sàn nhà.

Oliver vác tới một cái cưa. Cậu nghe nói phải bỏ $W$ ra khỏi $V$, nên định cưa bắt đầu từ chiếc đinh. Nhưng sàn nhà chẳng bị bớt đi chỗ nào. Mọi đường thẳng vẫn còn nguyên, kể cả $W$. Cái thay đổi là thứ ta gọi là một vector: bây giờ nó là cả một đường thẳng.

| | Trên sàn $V$ | Trong $V/W$ |
|---|---|---|
| Một vector | một chỗ trên sàn | cả một đường thẳng |
| Vector 0 | chiếc đinh | đường thẳng $W$ qua chiếc đinh |
| Tổng | đi quãng này rồi quãng kia | đường thẳng của chỗ dừng, ai đi cũng vậy |
| Đối của nan 1 | $(-1,-1)$ | đường thẳng của nan $-1$ |

Việc đi từ một chỗ sang đường thẳng của nó cũng là một ánh xạ. Nó tên là **ánh xạ thương** $q$, với $q(v)=v+W$. Nhiều sách còn gọi nó là phép chiếu chính tắc. Quy tắc của chúng ta nói rằng $q(u+v)=q(u)+q(v)$ và $q(cv)=c\,q(v)$, vậy $q$ tuyến tính. Đường thẳng nào cũng được $q$ đạt tới. Còn những vector bị $q$ đưa về vector 0 là những $v$ có $v+W=W$, tức là đúng những vector thuộc $W$. Vậy $W$ là hạt nhân của $q$, tập hợp tất cả những gì $q$ đưa về vector 0.

![Hình 4. Ánh xạ thương. Mỗi đường thẳng trên sàn trở thành một điểm mang số nan của nó, còn W trở thành vector 0.](figs/04-vi.svg)

$V/W$ lớn chừng nào? Đường thẳng của nan $n$ chạm mành ở chỗ $(0,\frac n2)$, nên nó bằng $\frac n2$ lần đường thẳng của $(0,1)$. Một vector là đủ dựng nên tất cả. Sàn nhà có $2$ chiều, còn $V/W$ có $1$ chiều.

## Giai điệu bỏ qua độ cao

Có phải lúc nào cũng tìm số chiều bằng phép trừ không? Ta xem một thứ cần ba con số. Lúc xúc than, bà Gessolk hay ngâm nga những giai điệu ba nốt. Với mỗi nốt, ta ghi nó cao hơn phím đàn piano thấp nhất bao nhiêu phím, và giữa hai phím cũng cho phép mọi độ cao ở giữa. Hôm thứ hai bà ngân $(2,3,5)$, hôm thứ ba bà ngân $(4,5,7)$, và ai nghe cũng bảo vẫn bài ấy, có điều cao hơn hai phím.

Vậy ở đây ta hẹn nhau bỏ qua chuyện bài hát bắt đầu ở độ cao nào, và $W$ là đường thẳng gồm mọi bội của $(1,1,1)$. Muốn đặt tên cho giai điệu, ta cho nó bắt đầu bằng $0$: lấy cả ba số trừ đi số đầu tiên.

$$(2,3,5)-2\,(1,1,1)=(0,1,3)=(4,5,7)-4\,(1,1,1)$$

![Hình 5. Hai giai điệu ba nốt, và cái tên chung khi cả hai cùng bắt đầu từ 0.](figs/05-vi.svg)

Phần tử này của lớp kề gọi là **dạng chuẩn** của nó. Hai giai điệu là một khi và chỉ khi dạng chuẩn của chúng bằng nhau. Trong dạng chuẩn có hai số được tự do chọn, và giai điệu nào cũng dựng được từ $(0,1,0)$, $(0,0,1)$ cùng một bội của $(1,1,1)$, phần mà ta đã hẹn bỏ qua. Vậy số chiều là $2$, tức $3-1$. Cho nốt đầu tiên thành $0$ là do ta chọn. Lấy nốt cuối cũng được, khi ấy có $(-3,-2,0)$, một cái tên khác của cùng giai điệu.

Trường hợp chung thì làm như sau. Lấy một cơ sở của $W$, chẳng hạn $w_1$ đến $w_k$, rồi thêm các vector $v_1$ đến $v_m$ cho đủ một cơ sở của $V$. Vector nào cũng dựng được từ các vector ấy, nghĩa là bằng một tổ hợp tuyến tính của chúng. Trong $V/W$, phần chứa các $w$ biến mất, nên các lớp kề của $v_1$ đến $v_m$ dựng nên tất cả. Cũng không có lớp kề nào thừa: nếu một tổ hợp tuyến tính của các $v$ bằng vector 0 trong $V/W$ thì tổ hợp ấy thuộc $W$, nên cũng là tổ hợp tuyến tính của các $w$. Với một cơ sở, điều đó chỉ xảy ra khi mọi hệ số đều bằng $0$. Vậy

$$\dim V/W=\dim V-\dim W$$

với mọi không gian $V$ có số chiều hữu hạn.

## Vì sao gọi là "thương"

Đã trừ số chiều, sao cái tên lại nhắc đến phép chia? Muốn hiểu thì phải đếm vector, mà trên sàn nhà rộng vô tận thì đếm không xuể. Nhưng trên chiếc đồng hồ năm giờ của Chương 1 thì đếm được. Ở đó người ta đếm $0,1,2,3,4$ rồi lại $0$. Năm là số nguyên tố, nên giờ nào khác $0$ cũng có nghịch đảo, và các giờ làm thành một trường. Các cặp giờ làm thành một sàn nhà nhỏ có $5\cdot5=25$ chỗ.

Cho $W$ là các bội của $(1,2)$. Có năm bội: $(0,0)$, $(1,2)$, $(2,4)$, $(3,1)$ và $(4,3)$. Để có dạng chuẩn của $(x,y)$, ta trừ đi $x\,(1,2)$, còn lại $(0,y-2x)$. Thế thì $(1,4)$ có tên là $(0,2)$. Còn $(3,3)$ có tên là $(0,3-6)$. Từ $0$ lùi ba giờ thì tới $2$, vậy cũng là $(0,2)$.

![Hình 6. 25 chỗ, tô màu theo lớp kề. Số ghi trong chấm là y - 2x tính trên đồng hồ này. Mỗi lớp kề có một phần tử ở cột đầu tiên, được khoanh tròn, và đó là tên của nó.](figs/06-vi.svg)

$25$ chỗ chia thành $5$ lớp kề, mỗi lớp $5$ phần tử, và $25/5=5$. Số vector thì được đem chia. Viết bằng lũy thừa, $5^2$ chia cho $5^1$ là $5^{2-1}$, và ở số mũ ta lại gặp phép trừ.

## Con đường đã đi

![Hình 7. Từ hai lối đi đến số chiều của không gian thương.](figs/07-vi.svg)

Nắp cửa lò cần một tay cầm gỗ mới, và Oliver cưa cho bà Gessolk một cái. Sau cửa lò, bà kể, có một mặt số. Xúc gì vào, mặt số cũng chỉ hiện ra một con số.

Nhìn con số ấy, ta biết được bao nhiêu về những gì đã xúc vào lò?

## Bí mật toán học

> **Định nghĩa.** Cho $W$ là không gian con của không gian vector $V$ trên trường $F$. Không gian thương $V/W$ là tập hợp mọi lớp kề $v+W$, với $(u+W)+(v+W)=(u+v)+W$ và $c\,(v+W)=cv+W$. Hai quy tắc này không phụ thuộc vào phần tử đại diện. Vector 0 của $V/W$ là $W$.
>
> **Ánh xạ thương.** $q:V\to V/W$, $q(v)=v+W$, là ánh xạ tuyến tính và toàn ánh, và $\ker q=W$.
>
> **Số chiều.** Nếu bổ sung một cơ sở của $W$ thành cơ sở của $V$ thì các lớp kề của những vector thêm vào là một cơ sở của $V/W$. Nếu $V$ có số chiều hữu hạn thì $\dim V/W=\dim V-\dim W$.

Dấu gạch chéo trong $V/W$ thuộc về cái tên, không bắt ta chia gì cả. Phần tử đại diện là một điểm bất kỳ của lớp kề. "Toàn ánh" nghĩa là lớp kề nào cũng được đạt tới, còn $\ker q$ là hạt nhân. Hai phép toán, ánh xạ $q$ và câu nói về cơ sở đúng trên mọi trường, kể cả cho không gian vô hạn chiều. Riêng phép trừ thì cần những con số hữu hạn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng hai lớp kề | Hai quãng đường, ai đi cũng được | Tính toán với các đường thẳng |
| Xác định đúng đắn | Hai người cùng chọn rồi so kết quả | Phát hiện quy tắc bị hỏng |
| Vector 0 của $V/W$ | Đường thẳng qua chiếc đinh | Biết khi nào một vật tính như không có |
| Ánh xạ thương $q$ | Từ sàn nhà lên tấm mành | Quên đi đúng $W$ |
| Dạng chuẩn | Giai điệu bắt đầu bằng 0 | Cho mỗi lớp kề một cái tên |
| $\dim V/W$ | Ba nốt bớt đi độ cao | Đếm phần còn lại |

## Thử nghĩ xem

1. Oliver có một quy tắc khác: với mỗi quãng đường, lấy con số thứ nhất của nó. Hai người cùng đi tới nan 1. Họ có chắc chắn được cùng một con số không? Vậy có thể nói "con số của nan 1" không?
2. Trong các giai điệu $(5,4,9)$, $(1,0,5)$ và $(3,2,6)$, những giai điệu nào là một?
3. Trong không gian, cho $W$ là mặt phẳng gồm mọi điểm $(x,y,0)$. Một vector của $\mathbb R^3/W$ là gì, vector 0 của nó là gì, và số chiều bằng bao nhiêu?

::: {.answers}
**Lời giải.** 1. Không. Quãng $(1,1)$ cho $1$ còn quãng $(3,2)$ cho $3$, mà cả hai đều tới nan 1. Vậy quy tắc không cho đường thẳng ấy một con số nào, nó không xác định đúng đắn trên các đường thẳng. 2. Các dạng chuẩn là $(0,-1,4)$, $(0,-1,4)$ và $(0,-1,3)$. Vậy hai giai điệu đầu là một. 3. Một vector là cả một mặt phẳng nằm ngang, gồm mọi điểm có cùng độ cao $z$. Vector 0 là mặt phẳng $z=0$, tức chính $W$. Một con số đủ gọi tên một mặt phẳng, nên số chiều là $1=3-2$.
:::

## Ghi chú lịch sử

**Không mới mà cũng không khó.** Trong một bài báo năm 1889, Otto Hölder giải thích ta được gì khi xếp các phần tử của một nhóm, tức một tập hợp có một phép toán tuân theo ba quy tắc, vào từng lớp rồi tính với các lớp ấy. Theo ông, ý này không mới mà cũng không khó, chỉ là chưa được coi trọng đúng mức. Vài năm sau người ta đã dùng chữ "thương" để gọi nó. Cũng năm ấy, Tübingen mời ông về giảng dạy, nhưng ông vừa suy sụp tinh thần, đang nằm trong một bệnh viện và không trả lời được. Anh trai ông là Eduard, giáo sư luật, đã nhận lời thay. Otto bình phục và đọc bài giảng nhậm chức vào tháng 6 năm 1890. Đặt một không gian con vào chỗ của nhóm con, các lớp của ông chính là những vệt sáng của chúng ta.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Otto Ludwig Hölder", và Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (Q)", MacTutor History of Mathematics Archive.*
