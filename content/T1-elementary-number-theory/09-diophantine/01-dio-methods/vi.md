---
title: Tiệm không thối tiền
form: 2
quote: "Tiệm không thối tiền. Tiệm có cho lời khuyên, nhưng chưa ai trả đúng giá lời khuyên ấy."
by: "Tấm bảng nhỏ, treo dưới tấm bảng lớn ở quầy tính tiền"
---

Ở cái tiệm duy nhất trong làng, ngay trên quầy tính tiền, có treo một tấm bảng: KHÔNG THỐI TIỀN, KHÔNG CHIA ĐÔI, KHÔNG CÃI. Làng này không cắt đôi bất cứ thứ gì. Bánh mì bán nguyên ổ, ván xẻ dài chẵn mét, còn hai người cùng thích một cái ghế thì một người đứng. Tiền chỉ có hai loại: đồng nhỏ giá $6$ và đồng lớn giá $10$. Người làng bảo làm gì có đồng tiền nào bé hơn, trừ khi ai đó lén đem tiền ra cắt.

Cô bé Alice và cậu bạn Oliver theo giáo sư Abel vượt mấy ngọn đồi đến đây để giúp bác Hollakarr dựng một cái kho. Bác Hollakarr là thợ mộc, một người phụ nữ cao lớn, tóc đỏ búi gọn, mỗi bên tai gài một cây bút chì: một cây để vẽ, một cây để đánh mất. Bác giao cho hai bạn một túi tiền cùng tờ giấy ghi những thứ phải mua. Đứng đầu tờ giấy là một chiếc bản lề, giá $15$.

Oliver đặt xuống hai đồng nhỏ, được $12$. Cậu rút lại một đồng, thay bằng đồng lớn, thành $16$. Mười lăm phút sau, trên quầy đã có bốn mươi đồng tiền, xếp dãy có, xếp đống có, lại có cả một ngọn tháp trông rất đáng ngại, còn sau lưng cậu thì người ta đã nối đuôi nhau đứng chờ. "Thế nào rồi cũng ra," cậu nói. "Có vô số cách xếp tiền mà."

Nói về số cách thì cậu đúng, và khổ một nỗi chính là ở chỗ ấy. Bốn mươi đống đầu đã sai thì vẫn còn đống thứ bốn mươi mốt. Làm sao dám chắc rằng trong vô số đống tiền ấy, tuyệt nhiên chẳng có đống nào đáng giá $15$?

## Một phương trình chỉ nhận số nguyên

Gọi $x$ là số đồng nhỏ, $y$ là số đồng lớn. Chiếc bản lề đòi hỏi thế này:

$$6x+10y=15$$

Nếu được dùng phân số thì chẳng có gì phải bàn: hai đồng rưỡi loại nhỏ là vừa đúng $15$. Nhưng ở đây ai cho trả nửa đồng? Đáp số phải là **số nguyên**, tức là $0,1,2,3,\dots$ hoặc các số âm $-1,-2,-3,\dots$

Một phương trình lập từ các ẩn và các số nguyên bằng phép cộng, trừ, nhân, mà ta chỉ nhận nghiệm nguyên, thì gọi là **phương trình Diophantus**, theo tên Diophantus ở thành Alexandria. Vậy cái tên này không tả hình dáng của phương trình, mà cho biết ai được phép bước qua cửa. Đứng trước cửa bao giờ cũng có ba câu hỏi. Phương trình có nghiệm hay vô nghiệm? Nếu có thì vài nghiệm hay vô số? Và ta đã tìm đủ hết chưa?

Alice không đụng đến đồng tiền nào. Cô chỉ nhìn. Đồng nhỏ giá chẵn, đồng lớn cũng giá chẵn. Vậy đống nào cũng phải có giá chẵn, dù là hai đồng hay hai triệu đồng. Mà $15$ thì lẻ. Chứng minh chỉ có thế, và người đứng sau Oliver được bước lên một bước.

Ta hãy dừng lại một chút, vì cả chương này xoay quanh chuyện vừa xảy ra. Oliver thử từng đống một. Alice tìm ra điều mà mọi đống tiền đều có, còn giá của chiếc bản lề thì thiếu.

::: {.verse}
**Giá của chiếc bản lề**

| Đồng sáu rồi đồng mười,
| Cậu bày ra đầy quầy.
| Sau lưng người nối đuôi,
| Đứng mỏi rã chân tay.
|
| "Thêm đồng nữa!" Cậu thêm,
| Tổng vẫn chẵn y nguyên.
| Mười lăm là số lẻ,
| Ngồi trên cao, lặng yên.
:::

## Cùng một giá, có thối và không thối

Món tiếp theo là hũ keo giá $14$. Số chẵn hẳn hoi, nên Oliver phấn chấn hẳn lên. Cậu thử $6+6$, $6+10$, rồi $10+10$, được $12$, $16$ và $20$. Chẳng cách nào ra $14$. Một bà khách đứng sau thấy thương. Trong giỏ bà có hai hũ, mua hết $28$, mà bà chỉ cần một. Bà nhường cho cậu hũ kia: cậu đưa bà bốn đồng nhỏ, bà đưa lại cậu một đồng lớn, thế là vừa khít:

$$6\cdot4+10\cdot(-1)=14$$

Số đồng tiền mà âm nghĩa là có đồng tiền đi ngược trở lại qua mặt quầy. Chủ tiệm thì nhất định lắc đầu, còn khách với nhau thì được. Cùng một phương trình, trong tiệm thì vô nghiệm, giữa đám khách thì có nghiệm. Vậy trước khi hỏi một phương trình có giải được hay không, phải hỏi xem những số nào được phép dùng.

![Hình 1. Các giá đến 30. Nếu được đưa lại tiền thì giá chẵn nào cũng trả được. Ở tiệm thì 2, 4, 8 và 14 cũng đành chịu, còn giá lẻ thì ai cũng chịu.](figs/01-vi.svg)

Vì sao khi được đưa lại tiền thì mọi giá chẵn đều trả được? Hai đồng nhỏ đi, một đồng lớn về, ta được $12-10=2$. Cứ bước từng bước $2$ thì đến được mọi số chẵn. Số $2$ ấy là ước chung lớn nhất của $6$ và $10$, viết là $\gcd(6,10)$ (ở trường thường viết là ƯCLN), và cặp tiền nào cũng có chuyện như vậy. Đống tiền nào cũng là bội của ước chung lớn nhất, và nếu được đưa lại thì ta ghép ra được chính ước chung ấy. Cách ghép là cứ lấy giá lớn trừ giá nhỏ, trừ đi trừ lại: $10-6=4$, rồi $6-4=2$, còn lại $4$ và $2$, trừ thêm lượt nữa là $2$ và $2$. Số nào gặp trên đường đi cũng là giá của một đống có đưa lại tiền, và số cuối cùng bao giờ cũng là ước chung lớn nhất. Cho nên $ax+by=c$ có nghiệm nguyên khi và chỉ khi $\gcd(a,b)$ là ước của $c$.

Còn cách nào khác để trả $14$ không? Năm đồng nhỏ đổi ngang ba đồng lớn, bên nào cũng là $30$. Vậy cứ đặt thêm năm đồng nhỏ, lấy về ba đồng lớn, giá vẫn y như cũ.

![Hình 2. Mỗi chấm là một cách trả 14 bằng những đồng tiền nguyên. Các chấm nằm trên một đường thẳng, từ chấm này sang chấm kế tiếp là 5 bước sang phải và 3 bước xuống dưới. Góc tô màu là nơi không có đồng nào đi ngược về, và ở đó vắng tanh.](figs/02-vi.svg)

Giữa các chấm ấy không còn cách trả nào bị bỏ sót. Giả sử hai đống tiền có giá bằng nhau. Bên này hơn bao nhiêu tiền về đồng nhỏ thì bên kia hơn bấy nhiêu tiền về đồng lớn. Viết theo số đồng thì là $6\cdot(\text{hiệu})=10\cdot(\text{hiệu})$. Chia cả hai vế cho $2$ thì $3$ lần hiệu này bằng $5$ lần hiệu kia, nên $5$ là ước của $3$ lần hiệu thứ nhất. Mà $3$ và $5$ nguyên tố cùng nhau, tức là không có ước chung nào ngoài $1$. Số $5$ không nằm trong số $3$ được thì phải nằm trong hiệu thứ nhất, vậy hiệu ấy là bội của $5$. Có một nghiệm và một bước nhảy là có cả danh sách.

Tiền là trường hợp dễ, vì chưa có ẩn nào nhân với ẩn nào. Khi bình phương và tích bước vào thì không còn luật chung nào cho mọi phương trình. Chỉ còn những cách hay dùng được, và phần còn lại của tờ giấy cần đúng ba cách như thế.

## Cách thứ nhất: viết thành một tích

Dòng thứ ba ghi: *$15$ viên gạch để nới cái nền vuông. Nới xong vẫn phải vuông.* Nếu nền cũ mỗi cạnh có $y$ viên, nền mới mỗi cạnh có $x$ viên, thì $15$ viên thêm vào là hiệu của hai bình phương:

$$x^2-y^2=15$$

Gạch mới ôm lấy hai cạnh của nền cũ, thành hình chữ L. Oliver định thử từng cái nền, bắt đầu từ cái bé. Nhưng Alice đã cắt một cánh của chữ L, đem ghép vào đầu cánh kia.

![Hình 3. Cái nền 4 nhân 4, trong góc là nền cũ 1 nhân 1. Chữ L gồm những viên gạch mới biến thành một hình chữ nhật, hai cạnh là hiệu và tổng của hai cạnh nền.](figs/03-vi.svg)

Trong ngôn ngữ đại số, đó là $x^2-y^2=(x-y)(x+y)$. Chữ L là một hình chữ nhật, và từ đây chẳng còn gì là vô tận nữa, vì $15$ viên gạch chỉ xếp được thành hai hình chữ nhật: $1\cdot15$ và $3\cdot5$. Nếu $x-y=3$ và $x+y=5$ thì $x=4$, $y=1$. Nếu hai cạnh là $1$ và $15$ thì nền được nới từ $7$ lên $8$. Danh sách đến đây là đủ.

Oliver bớt đi một viên rồi hỏi: thế $14$ thì sao? Các cặp là $1\cdot14$ và $2\cdot7$. Với cặp đầu, cậu cần $x-y=1$ và $x+y=14$, tức là hai lần $x$ bằng $15$, và ta lại đứng trước tấm bảng KHÔNG CHIA ĐÔI. Hai cạnh của hình chữ nhật hơn kém nhau $2y$, nên hoặc cùng lẻ, hoặc cùng chẵn. Cùng lẻ thì tích lẻ. Cùng chẵn thì tích chia hết cho $4$. Một số chẵn mà không chia hết cho $4$, như $14$ hay $1002$, thì chẳng có cặp nào như vậy. Thế nên trên đời không có cái nền vuông nào nới thêm $1002$ viên mà vẫn vuông.

Có khi ta chưa thấy tích ở đâu, phải tự tạo ra. Dòng kế tiếp cần một mặt bàn có diện tích bằng chu vi, đo cùng một đơn vị: $xy=2x+2y$. Ta chuyển hết sang một vế rồi cộng $4$ vào cả hai vế. Vế trái liền tách thành hai dấu ngoặc:

$$xy-2x-2y+4=(x-2)(y-2)=4$$

![Hình 4. Bớt đi của mặt bàn hai hàng và hai cột. Góc đậm bị bớt tới hai lần, nên phải trả lại 4. Phần còn lại là một hình chữ nhật có 4 ô.](figs/04-vi.svg)

Các cặp là $1\cdot4$ và $2\cdot2$, vậy bàn cỡ $3$ nhân $6$ hoặc $4$ nhân $4$. Hai thừa số âm cũng có tích bằng $4$, nhưng chúng cho ra những cạnh như $1$ và $-2$, mà bàn như thế thì ai ngồi ăn cho được.

## Cách thứ hai: nhìn phần còn dư

*Hai cái nền vuông, cả thảy $1003$ viên gạch.* Gạch đóng hộp, mỗi hộp bốn viên. Alice vẽ một cái nền cạnh chẵn, một cái nền cạnh lẻ, rồi xếp gạch của chúng trở lại vào hộp.

![Hình 5. Đếm theo bốn. Nền cạnh chẵn xếp vừa đầy các hộp. Nền cạnh lẻ thừa một viên ở chính giữa, quanh nó là bốn dải bằng nhau, và mỗi hộp nhận từ mỗi dải một viên.](figs/05-vi.svg)

Nền vuông thì vô số, nhưng cứ xếp vào hộp thì chỉ có hai loại: loại dư $0$ và loại dư $1$. Vậy chỉ phải xét bốn trường hợp.

| Nền thứ nhất dư | Nền thứ hai dư | Cộng lại dư |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 2 |

Trong bảng vắng số $3$. Mà $1003=4\cdot250+3$. Vậy hai cái nền ấy không tồn tại, không ai phải mất công đi tìm. Ta nói phương trình $x^2+y^2=1003$ vô nghiệm **modulo** $4$, nghĩa là: dù chỉ xét phần dư sau khi đếm theo bốn, hai vế cũng đã không khớp.

Đếm theo số nào thì phải khéo chọn. Với lập phương, số bốn nói được ít, còn số chín nói được nhiều. Mỗi số nguyên có dạng $3k$, $3k+1$ hoặc $3k-1$. Lập phương của $3k$ là bội của $9$, còn $(3k\pm1)^3=27k^3\pm27k^2+9k\pm1$ thì hơn hoặc kém một bội của $9$ đúng $1$ đơn vị. Vậy lập phương chia cho $9$ dư $0$, $1$ hoặc $8$. Cộng hai lập phương, ta được dư $0$, $1$, $2$, $7$ hoặc $8$. Mà $1003=9\cdot111+4$. Vậy $1003$ cũng không phải là tổng của hai lập phương.

Nhưng mấy cái hộp chỉ biết nói "không". Thử lấy $21$ viên. Số này dư $1$, và bảng chẳng phản đối số $1$. Ấy vậy mà bớt đi $1$, $4$, $9$ hay $16$ viên thì còn lại $20$, $17$, $12$ hay $5$, toàn những số không phải bình phương. Số dư bị cấm là một chứng minh. Số dư được phép thì mới chỉ nói: "có thể".

## Cách thứ ba: chỉ ra rằng số quá lớn

Dòng cuối là chuyện sơn tường. Ba người thợ phải cùng nhau sơn xong bức tường trong đúng một ngày. Làm một mình thì người thứ nhất cần $x$ ngày, người thứ hai $y$ ngày, người thứ ba $z$ ngày, đều là số nguyên dương. Mỗi ngày họ sơn được $\frac1x$, $\frac1y$ và $\frac1z$ bức tường:

$$\frac1x+\frac1y+\frac1z=1$$

Đây vẫn là một phương trình Diophantus, chỉ khoác thêm mấy phân số: nhân hai vế với $xyz$ là chúng biến mất. Oliver thở dài, vì bây giờ có tới ba ẩn. Nhưng ta cứ cho người nhanh nhất đứng đầu, tức là $x\le y\le z$. Nếu đến người nhanh nhất cũng cần $4$ ngày thì mỗi người sơn được nhiều nhất một phần tư, và bức tường còn trơ ra một mảng. Vậy $x$ không quá $3$. Đúng lúc ấy, danh sách vô tận co lại thành một danh sách ngắn.

| Người nhanh nhất | Phần để lại cho hai người kia | Nghiệm |
|---|---|---|
| $x=1$ | chẳng còn gì, và hai người thợ dỗi | không có |
| $x=2$ | $\frac12$, nên $y$ không quá $4$ | $(2;3;6)$ và $(2;4;4)$ |
| $x=3$ | $\frac23$, nên $y$ không quá $3$ | $(3;3;3)$ |
| $x\ge4$ | nhiều hơn sức của hai người | không có |

Hai giới hạn của $y$ cũng đến theo lối ấy. Nếu người thứ nhất sơn nửa bức tường mà hai người kia đều cần hơn $4$ ngày, họ sơn được nhiều nhất hai phần năm, chưa đủ nửa còn lại. Nếu còn hai phần ba mà cả hai đều cần hơn $3$ ngày, họ sơn được nhiều nhất một nửa, chưa đủ hai phần ba.

![Hình 6. Ba cách chia bức tường. Mỗi số là số ngày người thợ ấy cần nếu làm một mình.](figs/06-vi.svg)

Cả chứng minh này đứng vững nhờ một chữ "dương". Cứ thử cho một người thợ cần $-5$ ngày, nghĩa là mỗi ngày anh ta cạo đi một phần năm bức tường. Khi đó $\frac11+\frac15-\frac15=1$, và những nghiệm như thế thì có vô số.

## Con đường đã đi

![Hình 7. Bốn câu để hỏi một phương trình nghiệm nguyên. Đã nói "không" thì chắc chắn là không. Nếu chẳng cách nào giúp được thì phải nghĩ ra ý mới.](figs/07-vi.svg)

Liệu có một công thức chung nào, cứ bỏ phương trình Diophantus vào là nhận được chữ "có" hoặc "không"? Từ năm 1970 ta biết rằng không hề có, và dù khéo đến đâu cũng sẽ chẳng ai tìm ra. Vì thế chương này là một túi đồ nghề chứ không phải một cỗ máy. Và thường thì phải dùng hai món đồ nghề cùng một lúc.

::: {.verse}
**Khi có quá nhiều số để thử**

| Số kia dằng dặc không cùng,
| Thử từng số một biết chừng nào thôi?
| Một là viết tích mà coi:
| Vài ba cặp số, đếm chơi cũng vừa.
| Hai là đếm bốn, xem thừa:
| Nền vuông dư 1, 0, chừa 2, 3.
| Ba là chặn số lớn ra,
| Còn vài số nhỏ, thử qua là tường.
| Thử rồi, ngồi xuống bên đường,
| Biết là hết thật, thêm đường vào trà.
:::

Còn chiếc bản lề thì vẫn chưa mua được. Bác Hollakarr nghe kể thì cười. Bác sống ở làng này từ bé, và chưa bao giờ mua một chiếc bản lề. Bác mua hai chiếc, giá $30$, trả bằng ba đồng lớn.

Trên đường về, Alice lại nghĩ đến chữ L. Nới cái nền $4$ nhân $4$ thành $5$ nhân $5$ thì cần $9$ viên, mà $9$ cũng là một bình phương. Thế là hai bình phương cộng lại thành một bình phương: $16+9=25$. Chuyện này tình cờ, hay còn nhiều nữa? Bác Hollakarr thuộc lòng phép cộng ấy. Bác giắt nó ngay trong túi tạp dề, dưới hình dạng một sợi dây.

## Bí mật toán học

> **Phương trình Diophantus** là phương trình $f(x_1,\dots,x_n)=0$, trong đó $f$ là một đa thức có hệ số nguyên và các ẩn phải là số nguyên.
>
> **Phương trình bậc nhất.** Cho $a,b$ không cùng bằng $0$ và $g=\gcd(a,b)$. Phương trình $ax+by=c$ có nghiệm nguyên khi và chỉ khi $g$ là ước của $c$. Nếu $(x_0;y_0)$ là một nghiệm thì mọi nghiệm là
> $$x=x_0+\frac bg\,t,\qquad y=y_0-\frac ag\,t,\qquad t\in\mathbb Z.$$
>
> **Phân tích thành tích.** Nếu $n>0$ thì $x^2-y^2=n$ nghĩa là $(x-y)(x+y)=n$, và hai thừa số cùng chẵn hoặc cùng lẻ. Nếu $n$ chia cho $4$ dư $2$ thì phương trình vô nghiệm.
>
> **Số dư.** Nghiệm nguyên thì cũng là nghiệm modulo mọi $m$. Vậy chỉ cần vô nghiệm modulo một số $m$ nào đó là phương trình vô nghiệm. Bình phương đồng dư $0$ hoặc $1$ modulo $4$. Lập phương đồng dư $0$, $1$ hoặc $8$ modulo $9$.
>
> **Độ lớn.** Nếu một bất đẳng thức chỉ để lại hữu hạn trường hợp thì ta thử được hết.

Cách đọc các ký hiệu: $t\in\mathbb Z$ nghĩa là $t$ chạy qua mọi số nguyên, kể cả số âm, và mỗi $t$ cho một nghiệm. Với hũ keo, $g=2$ và $(x_0;y_0)=(4;-1)$, nên các nghiệm là $(4+5t;\,-1-3t)$. Đó chính là hàng chấm trong Hình 2.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Những số được phép | Đồng tiền đi ngược qua mặt quầy | Biết cái gì được tính là nghiệm |
| Ước chung | Đống tiền nào cũng chẵn | Nhìn một cái là xử xong $ax+by=c$ |
| Một nghiệm và một bước | Hàng chấm, 5 sang phải, 3 xuống dưới | Liệt kê mọi cách trả |
| Tích | Chữ L biến thành hình chữ nhật | Thay việc thử mãi bằng vài cặp số |
| Số dư | Viên gạch thừa ở giữa nền | Chứng minh phương trình vô nghiệm |
| Độ lớn | Bức tường mới sơn được ba phần tư | Chỉ để lại vài trường hợp |

## Thử nghĩ xem

1. Một bà khách có những đồng tiền giá $9$ và $15$, được phép đưa lại tiền. Bà trả được $21$ không? Còn $20$ thì sao?
2. Những cái nền vuông nào nới thêm $24$ viên gạch thì vẫn vuông?
3. Chứng minh rằng $x^2=3y^2+2$ không có nghiệm nguyên. Hãy đếm theo ba.

::: {.answers}
**Lời giải.** 1. Ước chung lớn nhất là $3$. Số này là ước của $21$, và chỉ cần đưa bốn đồng $9$, nhận về một đồng $15$: $36-15=21$. Mọi cách trả là $(4+5t;\,-1-3t)$. Còn $3$ không là ước của $20$, nên $20$ thì chịu. 2. Các cặp cùng chẵn là $2\cdot12$ và $4\cdot6$, cho ta $7^2-5^2$ và $5^2-1^2$. Vậy nền cũ có cạnh $5$ hoặc $1$. Các cặp $1\cdot24$ và $3\cdot8$ có một số lẻ, một số chẵn, nên không cho gì. 3. Mỗi số nguyên có dạng $3k$, $3k+1$ hoặc $3k-1$, và bình phương của nó chia cho $3$ dư $0$ hoặc $1$. Vế phải lại dư $2$. Vậy hai vế không thể bằng nhau.
:::

## Ghi chú lịch sử

**Người nhận phân số nhưng không nhận nợ.** Diophantus có lẽ sống ở Alexandria vào thế kỷ thứ ba. Bộ sách *Arithmetica* của ông chỉ tìm những đáp số dương, nhưng cho phép phân số. Phương trình $4=4x+20$ đòi một số âm, và ông gọi nó là "vô lý". Vậy những phương trình mang tên ông ngày nay vừa khó tính hơn ông, vừa dễ tính hơn ông. Ta đòi số nguyên, còn ông thì không. Ta cho đồng tiền đi ngược về qua mặt quầy, còn ông chắc đã mời cả đám khách ra ngoài.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Diophantus of Alexandria", MacTutor History of Mathematics Archive, University of St Andrews.*

**Không có công thức chung.** Năm 1900, David Hilbert đưa ra một danh sách bài toán nổi tiếng. Bài thứ mười hỏi một quy trình để sau hữu hạn bước thì biết được một phương trình Diophantus cho trước có nghiệm nguyên hay vô nghiệm. Ngày 3 tháng 1 năm 1970, Yuri Matiyasevich tin là mình đã có câu trả lời. Đến tối, ông tìm thấy một lỗi, và sáng hôm sau thì sửa được. Bài báo của ông trong năm ấy hoàn tất chứng minh rằng quy trình như thế không tồn tại. Ý tưởng ông cần đến từ một bài báo năm 1969 của Julia Robinson. Bởi vậy ta vẫn phải góp nhặt từng cách làm, như trên tờ giấy đi chợ của bác Hollakarr.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Yuri Vladimirovich Matiyasevich", MacTutor History of Mathematics Archive, University of St Andrews.*
