---
title: Hai chiếc bình
form: 2
quote: "Tôi vẫn đong đủ bốn lít đấy chứ. Chỉ có điều là không giữ được lâu."
by: "Cái ca thủng"
---

Vữa của bác thợ đá phải trộn với đúng bốn lít nước. Ba lít thì vữa bở ra, năm lít thì vữa chảy đi mất. Để đong nước, bác có một cái ca khắc vạch, và một buổi sáng cái ca bị thủng, lỗ thủng nho nhỏ, tròn xoe, nằm ngay dưới vạch thấp nhất. Trong bãi chỉ còn cái máy bơm, một cái chậu to, và hai chiếc bình trơn, không có vạch nào. Một bình chứa $3$ lít, bình kia chứa $5$ lít.

"Thì lấy bình năm lít, đổ bớt đi một ít, bác ạ," Oliver nói.

"Một ít là bao nhiêu?" bác thợ hỏi, và chẳng ai trả lời được câu ấy.

Có đong được $4$ lít bằng hai chiếc bình như thế không? Và còn đong được những lượng nào nữa?

![Hình 1. Tất cả những gì còn lại: máy bơm, chậu, bình 3 lít và bình 5 lít. Cái ca thì hỏng rồi.](figs/01-vi.svg)

## Chiếc bình chỉ biết nói một câu

Bình không có vạch chỉ biết chắc một lượng nước, mà cũng chỉ biết chắc khi đã đầy đến miệng. Vậy ta được phép làm hai việc. Một là đổ một bình đầy **vào chậu**. Hai là múc đầy một bình **từ chậu ra** rồi hắt xuống cỏ. Việc thứ nhất thêm $3$ hoặc $5$ lít, việc thứ hai bớt $3$ hoặc $5$ lít. Ở đây không được rót từ bình này sang bình kia, vì không rót thì tính sổ dễ hơn. Phần ghi chú lịch sử kể chuyện hai người đã làm như vậy.

Alice đổ vào chậu ba bình nhỏ. Rồi cô bé múc đầy bình to từ chậu ra và hắt đi.

$$3\cdot3-1\cdot5=4$$

![Hình 2. Nước trong chậu sau mỗi bước: 3, 6, 9 rồi còn 4 lít.](figs/02-vi.svg)

Rốt cuộc chỉ cần tính sổ: mỗi loại bình đã đổ vào mấy lần, trừ đi số lần múc ra. Con số có được từ $a$ và $b$ theo cách ấy gọi là một **tổ hợp nguyên** của $a$ và $b$, tên đầy đủ là tổ hợp tuyến tính với hệ số nguyên. Nó có dạng $a\cdot x+b\cdot y$, với $x$ và $y$ là số nguyên. Số nào âm thì loại bình đó được múc ra nhiều hơn đổ vào. Vậy $4$ là một tổ hợp nguyên của $3$ và $5$, với $x=3$ và $y=-1$. Khi làm thật thì đổ vào trước, múc ra sau, vì cái chậu không biết ghi nợ nước cho ai.

Alice làm tiếp, được gì cô ghi nấy.

| Số lít | Bình $3$ lít | Bình $5$ lít |
|---:|---:|---:|
| $1$ | $2$ | $-1$ |
| $2$ | $-1$ | $1$ |
| $3$ | $1$ | $0$ |
| $4$ | $3$ | $-1$ |
| $5$ | $0$ | $1$ |
| $6$ | $2$ | $0$ |
| $7$ | $4$ | $-1$ |
| $8$ | $1$ | $1$ |

Thật ra xong dòng đầu là cô có thể nghỉ tay. Đổ vào hai bình nhỏ, múc ra một bình to, trong chậu còn **một lít**. Đã đong được một lít thì đong được lần nữa, rồi lần nữa, nên số lít nguyên nào cũng đong được, miễn là chậu đủ lớn. Một trăm lít là $200$ bình nhỏ đổ vào và $100$ bình to múc ra. Có những cách ngắn hơn, nhưng ta chỉ hỏi có đong được hay không.

![Hình 3. Hai bình nhỏ vào, một bình to ra, lặp đi lặp lại. Sau mỗi vòng, chậu thêm được một lít.](figs/03-vi.svg)

## Đôi giày ướt của Oliver

Hôm sau, bác thợ đá đem cả hai bình ra chân cầu. Trong kho còn hai chiếc khác, loại $6$ lít và loại $15$ lít. Oliver muốn có sẵn bốn lít nước trước khi mọi người về. Cậu đổ vào, cậu múc ra, sau mỗi bước lại ghi xem trong chậu có bao nhiêu:

$$6,\ 12,\ 18,\ 3,\ 9,\ 24,\ 18,\ 3,\ 9,\ \dots$$

::: {.verse}
**Sáu mươi lượt đổ**

| Bình to đổ, nhỏ lại vơi,
| Nước thì vào chậu, nước rơi ra thềm.
| Sáu mươi lượt, ướt giày mềm,
| Bút ghi "chưa bốn", lại thêm một bình.
:::

Danh sách của cậu có sáu mươi con số, và không có số $4$. "Tớ chưa tìm ra thôi," cậu nói, rồi định làm tiếp.

Có phải chỉ cần kiên nhẫn là được? Danh sách không trả lời câu hỏi ấy. Sáu mươi lần không gặp số $4$ chẳng nói được gì về lần thứ sáu mươi mốt. Nhưng nhìn hai chiếc bình thì biết ngay. $3$ chia hết $6$, và $3$ chia hết $15$. Theo truyện 8.2, $3$ cũng chia hết mọi tổng và hiệu của chúng, dù mỗi loại lấy bao nhiêu lần:

$$6x+15y=3\cdot(2x+5y)$$

Vậy Oliver có đổ kiểu gì thì số lít trong chậu vẫn là bội của $3$. Mà $4$ thì không phải. Cậu có bơm cạn cả giếng, trong chậu cũng chẳng bao giờ có đúng bốn lít. Từ giờ không ai phải thử nữa.

![Hình 4. Với bình 6 lít và 15 lít, chỉ các bội của 3 mới xuất hiện. Mọi số của Oliver đều rơi vào những vạch lớn.](figs/04-vi.svg)

Thế có gặp được mọi bội của $3$ không? Có, vì gặp được chính số $3$: lấy một bình mười lăm, bớt hai bình sáu, còn $15-2\cdot6=3$. Lặp lại thì được $6$, $9$, $12$, muốn bao nhiêu cũng được.

## Lượng nhỏ nhất

Với hai bình đầu, lượng nhỏ nhất là $1$, và mọi lượng đều là bội của $1$. Với hai bình sau, lượng nhỏ nhất là $3$, và mọi lượng đều là bội của $3$. Với hai bình nào chứa số lít nguyên cũng sẽ như vậy.

Để hiểu vì sao, hãy giả sử có người nhầm về lượng nhỏ nhất. Người ấy chưa thấy dòng đầu của bảng và bảo rằng với $3$ và $5$ thì lượng nhỏ nhất là $2$ lít, vì $5-3=2$. Vậy ta thử lấy $2$ lít ấy đo bình $5$ lít. Đo được hai lần thì còn thừa: $5=2\cdot2+1$. Nhưng chỗ thừa cũng đong được. Đổ vào một bình năm, rồi lấy bớt hai lít, hai lần như thế. Lấy bớt hai lít nghĩa là làm ngược lại cách ban nãy: một bình năm múc ra, một bình ba đổ vào.

$$5-2\cdot(5-3)=2\cdot3-5=1$$

Vậy $2$ chưa phải là lượng nhỏ nhất. **Chính số dư đã tố cáo điều đó.**

Giờ đến hai bình bất kỳ. Gọi $d$ là lượng nhỏ nhất lớn hơn $0$ mà hai bình đong được. Lượng ấy có thật, theo Điều 8 trên tấm bảng ở truyện 8.1, vì mỗi bình đầy đã là một lượng như thế rồi. Lấy một lượng $m$ bất kỳ đong được, rồi đem $d$ đo $m$. Theo truyện 8.3, đo được $q$ lần và còn số dư $r$ nhỏ hơn $d$. Mà số dư ấy là $m-q\cdot d$. Tức là: đong $m$, rồi làm ngược cách đong $d$, $q$ lần. Vậy $r$ cũng đong được. Nếu $r$ lớn hơn $0$ thì ta có một lượng đong được mà nhỏ hơn cả lượng nhỏ nhất. Không thể có chuyện đó. Vậy $r=0$, và $d$ đo vừa khít $m$.

![Hình 5. Ở trên, bình 5 lít được đo bằng 2 lít. Ở dưới, lượng m bất kỳ được đo bằng d. Số dư màu cam cũng đong được, mà lại nhỏ hơn.](figs/05-vi.svg)

**Lượng nhỏ nhất chia hết mọi lượng đong được.** Nói riêng, $d$ chia hết cả hai bình, vì một bình đầy cũng là một lượng. Vậy $d$ là ước chung của hai bình. Có ước chung nào lớn hơn không? Số nào chia hết cả hai bình thì chia hết mọi tổ hợp nguyên của chúng, nên chia hết cả $d$. Thế thì số ấy không lớn hơn $d$. Vậy lượng nhỏ nhất mà hai bình đong được chính là ước chung lớn nhất của chúng. Từ truyện 8.4, Alice đã biết tìm số ấy bằng hai sợi dây.

| Hai bình | Lượng nhỏ nhất | Cách đong | Đong được những gì |
|---|---:|---|---|
| $3$ và $5$ | $1$ | $2\cdot3-1\cdot5$ | mọi số lít nguyên |
| $6$ và $15$ | $3$ | $-2\cdot6+1\cdot15$ | các bội của $3$ |
| $4$ và $6$ | $2$ | $-1\cdot4+1\cdot6$ | các bội của $2$ |
| $5$ và $10$ | $5$ | $1\cdot5+0\cdot10$ | các bội của $5$ |

Ở dòng đầu, lượng nhỏ nhất là $1$. Hai số có ước chung lớn nhất bằng $1$ gọi là hai số **nguyên tố cùng nhau**. $4$ và $9$ cũng nguyên tố cùng nhau, vì $1=9-2\cdot4$. Hai chiếc bình như thế đong được mọi số lít nguyên.

## Cách đong lấy ở đâu ra

Lượng nhỏ nhất đong được, điều đó đã chắc. Nhưng đong bằng cách nào? Với $252$ và $198$ thì chẳng ai muốn vừa đổ nước vừa mò. Cũng không cần mò, vì cây kéo ở truyện 8.4 đã chép sẵn cách đong. Ở đó, mỗi số dư được làm từ hai sợi dây đứng trước, nên truy đến cùng thì đều làm từ hai sợi đầu tiên.

Số dư đầu tiên được làm ngay từ hai sợi dây:

$$54=252-198$$

Số dư thứ hai là $36=198-3\cdot54$. Thay $54$ bằng $252-198$:

$$36=198-3\cdot252+3\cdot198$$

$$36=4\cdot198-3\cdot252$$

Vốn đã có một sợi $198$, thêm ba sợi thành bốn. Số dư thứ ba là $18=54-36$. Lần này ta thay cả hai số:

$$18=(252-198)-(4\cdot198-3\cdot252)$$

$$18=4\cdot252-5\cdot198$$

Ở đây $-(-3\cdot252)$ là $+3\cdot252$, theo quy tắc ở truyện 8.1. Vậy có $1+3=4$ sợi dài, còn sợi ngắn thì bớt cả thảy $1+4=5$ sợi. Thử lại: $4\cdot252=1008$, $5\cdot198=990$, hiệu là $18$.

Cách đong không phải chỉ có một. Hãy múc ra năm bình nhỏ và đổ vào ba bình to. Nước trong chậu không đổi, vì $3\cdot5-5\cdot3=0$. Ghép việc ấy vào $3\cdot3-5$ thì được $2\cdot5-2\cdot3$, và đó cũng là $4$ lít.

## Hai chậu bằng nhau

Alice bèn lấy riêng một chậu, chỉ dùng bình $6$ lít mà đổ vào. Oliver lấy chậu khác, chỉ dùng bình $15$ lít. Khi nào hai chậu có lượng nước bằng nhau?

Chậu của cô lần lượt có $6,12,18,24,30$ lít, chậu của cậu có $15$ rồi $30$ lít. Vậy lần đầu tiên là ở $30$ lít, rồi sẽ đến $60$, $90$ và cứ thế. Số mà cả $a$ lẫn $b$ đều chia hết gọi là bội chung của $a$ và $b$. Bội chung nhỏ nhất lớn hơn $0$ gọi là **bội chung nhỏ nhất**, ở trường viết tắt là BCNN. Với $6$ và $15$, số ấy là $30$.

## Con đường đã đi

![Hình 6. Không thể có số dư, nên lượng nhỏ nhất là ước chung. Ước chung nào cũng chia hết nó, nên nó là ước chung lớn nhất.](figs/06-vi.svg)

Oliver định cứ đổ mãi để xem lượng nào không đong được. Bây giờ chỉ cần tìm ước chung lớn nhất của hai bình là biết cho mọi lượng cùng một lúc. Giày của cậu nằm trên bờ tường chờ khô.

::: {.verse}
**Lượng nhỏ nhất**

| "Tôi đây nhỏ nhất, xin thưa,
| Đo hai bình ấy đều vừa, mới hay.
| Giả như còn sót chút này,
| Thì đong được nó, xong ngay, khó gì.
|
| Bé hơn bé nhất là chi?
| Thôi đừng mơ nữa, mang đi phơi giày."
:::

Bác thợ đá đã từ chân cầu về. Bác chẳng bao giờ viết ra số viên đá đem vào kho. Cứ mỗi viên, bác khắc một vạch lên tường, và bức tường sắp hết chỗ. Phải viết một số lớn thế nào để vừa một bức tường?

## Bí mật toán học

> **Đẳng thức Bézout.** Cho hai số nguyên $a$ và $b$ không đồng thời bằng $0$. Số dương nhỏ nhất có dạng $ax+by$, với $x$ và $y$ nguyên, là $\gcd(a,b)$. Vậy có hai số nguyên $x$ và $y$ sao cho
>
> $$ax+by=\gcd(a,b).$$
>
> **Những gì đong được.** Phương trình $ax+by=c$ có nghiệm nguyên khi và chỉ khi $\gcd(a,b)\mid c$.
>
> **Nguyên tố cùng nhau.** $a$ và $b$ **nguyên tố cùng nhau** nếu $\gcd(a,b)=1$. Điều đó xảy ra khi và chỉ khi $ax+by=1$ có nghiệm nguyên. Nếu $a$ và $b$ nguyên tố cùng nhau và $a\mid bc$ thì $a\mid c$.
>
> **Bội chung nhỏ nhất.** Với $a,b>0$, gọi $m$ là số dương nhỏ nhất mà cả $a$ lẫn $b$ đều chia hết. Mọi bội chung đều là bội của $m$, và $\gcd(a,b)\cdot m=a\cdot b$.

Cách đọc các ký hiệu: $ax+by$ là lượng nước trong chậu, $x$ đếm số bình $a$ lít, $y$ đếm số bình $b$ lít. Vì sao $a\mid bc$ thì $a\mid c$, khi $a$ và $b$ nguyên tố cùng nhau? Lấy $a=5$ và $b=3$. Từ $1=2\cdot3-5$ suy ra $c=2\cdot3c-5c$. Nếu $5$ chia hết $3c$ thì $5$ chia hết cả hai phần, nên chia hết $c$. Với bội chung, lý do giống như với lượng nhỏ nhất: số dư, nếu có, sẽ là một bội chung còn nhỏ hơn. Đẳng thức cuối cùng thì ở đây ta tạm tin. Với $6$ và $15$, đẳng thức nói rằng $3\cdot30=90=6\cdot15$. Chứng minh nằm trong cuốn cẩm nang đi kèm tập này, ở mục 8.5 của cuốn ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổ hợp nguyên $ax+by$ | Bình đầy đổ vào, bình đầy múc ra | Tả hết những gì hai bình đong được |
| Chia hết cả hai thì chia hết tất cả | Những vạch lớn ở các bội của $3$ | Biết ngay lượng nào không đong được |
| Lượng nhỏ nhất | Số dư nhỏ quá mức cho phép | Hiểu vì sao đong được ước chung lớn nhất |
| Cách đong | Các nhát kéo được chép lại | Tìm $x$ và $y$ mà khỏi phải mò |

## Thử nghĩ xem

1. Với bình $3$ lít và bình $4$ lít, ta đong được $2\cdot3-4=2$ lít. Có phải vì thế mà $2$ là ước chung lớn nhất của $3$ và $4$ không?
2. $8$ chia hết $6\cdot4$ mà không chia hết $6$, cũng không chia hết $4$. Vì sao điều này không trái với câu về hai số nguyên tố cùng nhau?
3. Bội chung nhỏ nhất của $4$ và $6$ là số nào? Nhân số ấy với ước chung lớn nhất của chúng thì được bao nhiêu, và vì sao $4\cdot6$ không phải là bội chung nhỏ nhất?

::: {.answers}
**Lời giải.** 1. Không. Đong được $2$ lít thì mới biết ước chung lớn nhất chia hết $2$. Ở đây ước ấy bằng $1$, vì $4-3=1$. Chỉ lượng nhỏ nhất mới là ước chung lớn nhất. 2. Câu ấy chỉ nói về hai số nguyên tố cùng nhau. Còn $8$ và $6$ có ước chung $2$, $8$ và $4$ có ước chung $4$. Bình $8$ lít và bình $6$ lít không đong được một lít, nên chứng minh kia không áp dụng được. 3. Là $12$, vì các bội của $6$ bắt đầu bằng $6$ và $12$, mà $4$ không chia hết $6$. Ước chung lớn nhất là $2$, và $2\cdot12=24=4\cdot6$. Số $24$ cũng là một bội chung, nhưng $12$ nhỏ hơn.
:::

## Ghi chú lịch sử

**Hai chiếc bình và một quả bom.** Trong bộ phim "Die Hard: With a Vengeance" năm 1995, có hai người đàn ông đứng bên một đài phun nước công cộng. Họ phải đong đúng $4$ gallon nước, trong tay chỉ có một bình $5$ gallon và một bình $3$ gallon. Không làm được thì bom sẽ nổ. Họ không có chậu, nước nằm ngay trong hai bình, và họ rót từ bình này sang bình kia. Nhưng cách tính sổ vẫn thế: số bình đầy lấy từ đài phun, trừ đi số bình đã đổ bỏ. $5+5-3-3=4$. Giá như hai bình chứa $6$ và $15$ gallon thì phim đã ngắn hơn nhiều.

*Nguồn: E. W. Weisstein, "Three Jug Problem", MathWorld.*

**Một cuốn sách toàn bài toán vui.** Câu đố rót nước đã có từ lâu. Năm 1612, người Pháp Claude Gaspar Bachet cho in một tuyển tập "những bài toán vui và thú vị làm bằng các con số". Một bài yêu cầu chia $24$ ounce chất lỏng thành ba phần bằng nhau, mà chỉ có các bình $5$, $11$ và $13$ ounce. Cuốn sách được in lại nhiều lần, lần cuối vào năm 1959. Đẳng thức trong khung mang tên một người Pháp khác, Étienne Bézout, người viết sách giáo khoa cho hải quân và pháo binh. Trong ba số $5$, $11$ và $13$ của Bachet, hai số nào cũng nguyên tố cùng nhau.

*Nguồn: MacTutor, "Claude Gaspar Bachet de Méziriac" và "Étienne Bézout".*
