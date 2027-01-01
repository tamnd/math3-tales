---
title: Thứ nuốt những bước đi
form: 2
quote: "Tôi chỉ đi từ đây sang kia thôi mà. Biết có người đọc bước chân thì tôi đã bước cho đẹp."
by: "Một người leo núi, trước quầy chỉ đường"
---

Euclid vừa đi ngang tấm bản đồ, và bây giờ nó nhận được hóa đơn.

Bàn vừa có chỗ trống là bà Sevlumma trải bản đồ ra, vì bà muốn tô mực nốt những đường cuối cùng ngay đêm nay. Con mèo rời tờ giấy gói, vươn vai, rồi băng qua dãy núi giấy để sang phía đèn ấm hơn. Trên bản đồ, nó đặt chân xuống điểm $(1;2)$, và từ đó chỉ bước đúng một bước: 3 về đông và 1 về bắc. Mẩu giấy mà bà Sevlumma đặt trước mặt nó ghi: *13*.

"Mười ba cái gì ạ?" Alice hỏi.

"Mười ba, cho bước này, tại điểm này," bà Sevlumma đáp. "Bác từng đứng ngay cạnh nó rồi."

Rồi bà kể cho hai bạn nghe về những kẻ nuốt bước. Ngoài núi kia, ở mỗi điểm có một kẻ nhỏ xíu ngồi yên mà chẳng ai để ý. Nó không bao giờ rời chỗ. Nó chờ tới khi có ai bước một bước ở đó, nuốt bước ấy, rồi nói ra một con số. Trong bụng một kẻ như thế có gì? Và làm sao nó biết được cả một con đường, khi suốt đời nó chỉ biết mỗi một điểm?

## Kẻ ngồi ở (1; 2) nói gì

Alice thử ngay. Cô đưa cho kẻ ngồi ở $(1;2)$ hết bước này tới bước khác, lần nào cũng bước đúng từ điểm ấy, rồi chép lại câu trả lời.

| Bước đi | Con số | |
|---|---:|---|
| $(1;0)$, sang đông một | $4$ | |
| $(0;1)$, lên bắc một | $1$ | |
| $(3;1)$, con mèo | $13$ | $3\cdot4+1\cdot1$ |
| $(6;2)$, gấp đôi con mèo | $26$ | gấp đôi số cũ |
| $(-3;-1)$, con mèo quay về | $-13$ | số cũ với dấu trừ |
| $(3;2)$, con mèo và thêm một về bắc | $14$ | $13+1$ |

Kẻ này công bằng. Bước gấp đôi thì nó cho con số gấp đôi, hai bước nối lại thành một thì nó cho tổng của hai con số. Trong tập A1, tính chất ấy gọi là tuyến tính. Vì thế chỉ cần biết hai câu trả lời là biết hết: 4 cho mỗi bước về đông, 1 cho mỗi bước về bắc.

Viết điều ấy ra thế nào? Ta cần hai kẻ nuốt bước thuộc loại đơn giản nhất. Kẻ thứ nhất chỉ nhìn xem bước đi sang đông bao nhiêu rồi nói số ấy. Nó tên là $dx$. Kẻ thứ hai nói bước đi lên bắc bao nhiêu, tên là $dy$. Với con mèo, $dx$ đáp 3 và $dy$ đáp 1. Trước nay $dx$ đứng ở cuối một tích phân, trông như một số bé tí. Ở đây nó là một kẻ nhỏ đọc một con số của bước đi, còn bước ấy thì dài bao nhiêu cũng được. Vậy kẻ ngồi ở $(1;2)$ là $4\,dx+1\,dy$: bốn lần điều kẻ thứ nhất nói, cộng một lần điều kẻ thứ hai nói.

![Hình 1. Bước chân của con mèo trên bản đồ và tờ hóa đơn. Một kẻ đọc số 3, kẻ kia đọc số 1.](figs/01-vi.svg)

Ở điểm khác lại có kẻ khác ngồi. Tại $(x;y)$, gió thổi về đông mạnh $y^2$ và về bắc mạnh $x$; kẻ ngồi ở đó cho biết gió giúp ta bao nhiêu dọc theo bước đi. Thế là Alice có câu trả lời cho câu hỏi của mình: gió mạnh 4 đã đẩy con mèo 3 kilômét về đông, gió mạnh 1 đã đẩy nó 1 kilômét về bắc, cộng lại là 13. Tất cả bọn chúng gom lại viết vừa một dòng:

$$\omega=y^2\,dx+x\,dy.$$

![Hình 2. Kẻ ngồi ở bốn điểm khác nhau cùng nhận một bước, 3 về đông và 1 về bắc, và mỗi kẻ đáp một con số khác. Bước đi được vẽ ngắn lại còn một phần ba.](figs/02-vi.svg)

Tại $(1;2)$ dòng này là $4\,dx+dy$. Tại $(2;1)$ nó là $dx+2\,dy$, và với bước của con mèo thì cho 5. Tại $(0;-1)$ chỉ còn lại $dx$, và nó đáp 3. Tại $(0;0)$ bước nào nó cũng cho 0. Một dòng như thế, với một kẻ nuốt bước tuyến tính ở mỗi điểm, gọi là **dạng vi phân bậc 1**, hay **1-dạng**. Điểm đứng nằm trong các chữ $x$, $y$ ở phía trước. Còn bước đi thì nằm trong $dx$ và $dy$.

## Kẻ nuốt bước đếm đường mức

Ta cũng có thể vẽ một kẻ nuốt bước thành hình. Quanh $(1;2)$, hãy đánh dấu điểm cuối của mọi bước mà nó đáp 1. Đó là những bước có $4\cdot\text{đông}+1\cdot\text{bắc}=1$, và các điểm cuối ấy nằm trên một đường thẳng. Những bước được số 2 kết thúc trên đường thẳng kế tiếp, song song với đường trước, và cứ thế. Bây giờ chỉ cần nhìn xem một bước cắt qua bao nhiêu đường.

![Hình 3. Kẻ nuốt bước 4 dx + dy vẽ thành các đường thẳng quanh chỗ nó ngồi. Bước của con mèo bắt đầu ở đường số 0 và kết thúc trên đường số 13.](figs/03-vi.svg)

Hình này giống một tấm bản đồ với các đường mức, và có một kẻ nuốt bước mà với nó thì đúng là như vậy. Trên bản đồ quanh nhà gỗ, ngay tại nhà gỗ, cứ sang đông một kilômét thì độ cao tăng 300 mét, lên bắc một kilômét cũng thế. Kẻ nuốt bước của độ cao ở đó là $300\,dx+300\,dy$. Với bước $(0{,}1;\,0{,}1)$ nó cho $30+30=60$ mét. Độ cao thật tại $(0{,}1;\,0{,}1)$ là $1259{,}8$, tức là hơn nhà gỗ $59{,}8$ mét. Nó chỉ biết độ dốc ngay chỗ mình ngồi. Các đường của nó thẳng, còn các đường mức trên bản đồ thì cong, và hai thứ chỉ khớp nhau ở sát nhà gỗ. Thay một phần mười bằng một phần trăm thì nó cho 6 mét, mà số thật là $5{,}9998$.

Kẻ này viết là $df$, gọi là **vi phân** của độ cao $f$:

$$df=\frac{\partial f}{\partial x}\,dx+\frac{\partial f}{\partial y}\,dy.$$

Nếu lấy chính hàm $x$, tức là đã sang đông bao xa, làm độ cao thì vi phân của nó là $dx$. Tên $dx$ từ đó mà ra.

## Cả con đường trong một miếng

Oliver muốn biết bọn chúng nói gì về cả một con đường. Cậu lấy con đường cong $(t;\,t^2)$ từ $(0;0)$ tới $(1;1)$, lấy những kẻ nuốt bước $y\,dx+x\,dy$, và vì không thích mất thì giờ, cậu dọn cả con đường thành một miếng, sang đông 1 và lên bắc 1, ngay tại điểm xuất phát. Kẻ ngồi ở $(0;0)$ có số 0 trước $dx$ và số 0 trước $dy$. Nó ăn sạch, rồi nói: 0.

::: {.verse}
**Phép lịch sự trên bàn ăn**

| Cả con đường một miếng
| Dọn ở chỗ đầu tiên.
| Nó ăn không sót mẩu,
| Lau miệng, rồi ngồi yên.
|
| Hỏi nó: bao nhiêu đấy?
| Nó đáp: chẳng có gì.
| Chỗ ngồi bằng phẳng quá,
| Đâu biết dốc đường đi.
|
| Vậy đường đem cắt nhỏ,
| Miếng bắt đầu nơi nào
| Thì mời nơi ấy nếm,
| Rồi cộng lại, xem sao.
:::

Con đường đi qua nhiều điểm, mà mỗi điểm có một kẻ riêng. Vậy phải cắt đường thành những miếng nhỏ, rồi dọn mỗi miếng ở đúng nơi miếng ấy bắt đầu. Với hai miếng thì thế này. Miếng đầu, từ $(0;0)$ tới $(\frac12;\frac14)$, lại cho 0. Miếng thứ hai bắt đầu ở $(\frac12;\frac14)$, nơi có $\frac14dx+\frac12dy$ ngồi, và là bước $(\frac12;\frac34)$. Ta được $\frac18+\frac38=\frac12$.

| Số miếng | $1$ | $2$ | $4$ | $10$ | $100$ |
|---|---:|---:|---:|---:|---:|
| Tổng các câu trả lời | $0$ | $0{,}5$ | $0{,}75$ | $0{,}9$ | $0{,}99$ |

![Hình 4. Con đường cắt thành một miếng và thành bốn miếng. Mỗi miếng được dọn ở điểm đầu của nó, con số bên cạnh là câu trả lời.](figs/04-vi.svg)

Với $n$ miếng thì tổng là $1-\frac1n$, vì sao thì lát nữa sẽ thấy. Cắt càng nhỏ, tổng càng gần 1. Con số ấy gọi là tích phân của dạng dọc theo con đường. Không cần cắt cũng tìm được nó. Vào lúc $t$ ta đứng ở $(t;t^2)$, nơi có $t^2dx+t\,dy$ ngồi. Trong một khoảng ngắn $dt$, ta sang đông $1\,dt$ và lên bắc $2t\,dt$. Kẻ ngồi ở đó cho $t^2+2t^2=3t^2$ nhân với $dt$, nên

$$\int_\gamma y\,dx+x\,dy=\int_0^1 3t^2\,dt=1.$$

Chữ $\gamma$, đọc là gamma, một chữ cái Hy Lạp, là tên của con đường. Đây chính là tích phân đường của Chương 12, và bây giờ ta biết thứ gì vẫn đứng dưới dấu tích phân ấy bấy lâu.

Vì sao lại đúng bằng 1? Vì những kẻ này đếm đường mức. Hàm $xy$ có hai độ dốc là $y$ và $x$, nên $y\,dx+x\,dy$ là vi phân của nó. Ở cuối đường $xy=1$, ở đầu đường $xy=0$, nên hai đầu đường cho $1-0$. Đó là dòng đầu trong bảng của Alice ở Truyện 16.1. Còn $\frac1n$ bị thiếu thì sao? Trong mỗi miếng, $xy$ thật ra tăng nhiều hơn số mà kẻ ngồi ở đầu miếng đưa ra, nhiều hơn đúng bằng bước về đông nhân với bước về bắc. Với $n$ miếng, mỗi bước về đông là $\frac1n$, còn mọi bước về bắc cộng lại là 1. Vậy cả thảy thiếu $\frac1n$.

Không phải kẻ nào cũng đếm đường mức. Hãy lấy $-y\,dx+x\,dy$ và đi một vòng trên đường tròn bán kính 1. Ở góc $t$ ta đứng tại $(\cos t;\sin t)$ và đi $(-\sin t;\cos t)\,dt$. Kẻ ngồi đó cho $(\sin^2t+\cos^2t)\,dt=dt$, cả vòng cộng lại được $2\pi$. Nhưng ai về lại chỗ xuất phát thì cao đúng bằng lúc đầu, nên nếu là kẻ nuốt bước của một độ cao, nó phải báo 0 cho cả vòng. Vậy không có độ cao nào trên đời có vi phân là $-y\,dx+x\,dy$.

![Hình 5. Bên trái là một con đường từ chỗ trũng lên đỉnh: nó uốn thế nào thì những kẻ nuốt bước của độ cao cũng cho 1600 trừ 800. Bên phải là một vòng tròn mà bước nhỏ nào cũng cho một ít, lần nào cũng mang dấu cộng.](figs/05-vi.svg)

## Sao không vẽ mũi tên?

"Bốn và một," Oliver nói. "Thế thì cháu vẽ một mũi tên, sang đông 4, lên bắc 1, cũng được mà."

Được chứ, và tích vô hướng của mũi tên ấy với bước đi cũng cho 13. Nhưng bà Sevlumma từng khổ vì chuyện này. Hồi trẻ, bà vẽ một tấm bản đồ mà mọi thứ đều đếm bằng nửa kilômét. Trên đó bước của con mèo không còn là $(3;1)$ mà là $(6;2)$. Mũi tên trên bản đồ cũng là một thứ giống bước đi, nên các con số của nó cũng lớn gấp đôi, và $(4;1)$ thành $(8;2)$. Tích vô hướng khi ấy là $48+4=52$, và con mèo phải trả gấp bốn chỉ vì có người đổi đơn vị. Kẻ nuốt bước thì giống như giá tiền cho mỗi kilômét, mà nửa kilômét thì chỉ tính nửa giá:

| Đếm bằng | Bước đi | Kẻ nuốt bước | Hóa đơn |
|---|---|---|---:|
| kilômét | $(3;1)$ | $4\,dx+1\,dy$ | $3\cdot4+1\cdot1=13$ |
| nửa kilômét | $(6;2)$ | $2\,dx+\frac12\,dy$ | $6\cdot2+2\cdot\frac12=13$ |

Hóa đơn vẫn như cũ. Vì thế muốn cộng dọc theo một con đường thì ta dùng dạng. Chừng nào vẫn dùng một cây thước, ta cứ việc đổi qua đổi lại: trường vector $(P;Q)$ và dạng $P\,dx+Q\,dy$ có cùng các con số.

## Con đường đã đi

![Hình 6. Từ một bước chân tới cả con đường.](figs/06-vi.svg)

Euclid chưa trả tiền. Nó nằm lên tờ hóa đơn. Phía dưới còn trống mấy dòng, và bà Sevlumma viết vào đó bằng thứ chữ nhỏ bà vẫn dùng để ghi tên các con suối:

::: {.verse}
**Dòng chữ nhỏ cuối hóa đơn**

| Mỗi nơi có một kẻ ngồi,
| Chờ ai cất bước, nuốt rồi nói ra.
| Bước dài gấp bốn, gấp ba,
| Số kia cũng gấp đúng là bấy nhiêu.
|
| Quay lưng, dấu đổi ngược chiều,
| Đổi nơi bước ấy, số nhiều, số vơi.
| Đường dài cắt nhỏ từng nơi,
| Miếng nào chỗ nấy, đem mời rồi ghi.
|
| Nếu là kẻ đếm mức thì
| Hai đầu là đủ, cần chi khúc vòng.
:::

Đêm đã khuya, mà phần còn lại của bản đồ vẫn đang chờ. Alice nhìn mặt bàn, nơi dãy núi giấy nằm bẹt ra. Một bước chân là một đoạn thẳng, nó không có bề rộng. Muốn gieo một thửa ruộng, vá một mái nhà hay căng một tấm lưới thì phải có hai bước, mỗi bước về một phía. Một thứ chờ đủ hai bước rồi mới nói ra con số thì làm việc thế nào?

## Bí mật toán học

> **Dạng vi phân bậc 1** trên tập mở $U$ của $\mathbb R^n$: $\omega=a_1\,dx_1+\dots+a_n\,dx_n$, trong đó $a_1,\dots,a_n$ là các hàm trên $U$. Tại điểm $\mathbf x$, nó biến bước $\mathbf v=(v_1;\dots;v_n)$ thành số $\omega(\mathbf x)(\mathbf v)=a_1(\mathbf x)\,v_1+\dots+a_n(\mathbf x)\,v_n$.
>
> **Những viên gạch:** $dx_i(\mathbf v)=v_i$. **Tuyến tính:** tại mỗi điểm $\omega(s\mathbf v+t\mathbf w)=s\,\omega(\mathbf v)+t\,\omega(\mathbf w)$.
>
> **Vi phân** của hàm $f$ có các độ dốc liên tục: $df=\dfrac{\partial f}{\partial x_1}\,dx_1+\dots+\dfrac{\partial f}{\partial x_n}\,dx_n$.
>
> **Tích phân dọc theo đường** $\gamma$ từ $t=a$ tới $t=b$: $\displaystyle\int_\gamma\omega=\int_a^b\omega(\gamma(t))\bigl(\gamma'(t)\bigr)\,dt$.
>
> **Hai đầu:** $\displaystyle\int_\gamma df=f(\gamma(b))-f(\gamma(a))$.

Ký hiệu $\omega(\mathbf x)(\mathbf v)$ đọc từ trái sang phải: cái dạng, điểm nó ngồi, bước nó nuốt. Tập mở là vùng đất không kể hàng rào, để quanh mỗi điểm còn một ít chỗ mà bước. Khi có $n$ hướng thì một bước có $n$ con số, và $x_1,\dots,x_n$ là tên các hướng. Mũi tên $\gamma'(t)$ là vận tốc trên đường vào lúc $t$; con đường phải có vận tốc ấy, có thể trừ vài góc gãy. Các hàm $a_i$ phải liên tục trên đường.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| 1-dạng | Ở mỗi điểm có kẻ nuốt một bước | Gọi tên thứ đứng dưới dấu tích phân đường |
| $dx$ và $dy$ | Đọc một con số của bước đi | Ghép nên mọi 1-dạng |
| Tuyến tính | Bước mèo gấp đôi, hóa đơn gấp đôi | Biết hai câu trả lời là biết hết |
| Vi phân $df$ | Đếm đường mức | Ước lượng một đoạn lên dốc ngắn |
| Tích phân dọc theo đường | Nhiều miếng, miếng nào chỗ nấy | Cộng dồn dọc theo một con đường |
| Dạng và mũi tên | Hóa đơn tính bằng nửa kilômét | Đổi thước mà hóa đơn vẫn như cũ |

## Thử nghĩ xem

1. Tại điểm $(1;1)$, dạng $x\,dy-y\,dx$ nói gì về bước $(2;3)$?
2. Lấy $f(x;y)=x^2+3y$. Tại $(2;5)$, $df$ nói gì về bước $(1;1)$, và $f$ thật sự tăng bao nhiêu? Vì sao hai số không bằng nhau?
3. Hãy cho $y^2dx+x\,dy$ nuốt con đường cong $(t;t^2)$ từ $(0;0)$ tới $(1;1)$, rồi con đường thẳng $(t;t)$. Có độ cao nào nhận dạng này làm vi phân không?

::: {.answers}
**Lời giải.** 1. Tại $(1;1)$ dạng ấy là $dy-dx$, và nó nói $3-2=1$. 2. Hai độ dốc là $2x=4$ và $3$, nên $df$ nói $4+3=7$. Thật ra $f$ tăng từ $19$ lên $27$, tức là $8$. Kẻ nuốt bước chỉ biết độ dốc tại $(2;5)$, mà dọc đường thì $2x$ đã lớn lên. 3. Trên đường cong ta cộng $t^4+t\cdot2t$, được $\frac15+\frac23=\frac{13}{15}$. Trên đường thẳng ta cộng $t^2+t$, được $\frac13+\frac12=\frac56$. Nếu dạng này đếm đường mức thì hai đường phải cho cùng một số, vì hai đầu của chúng như nhau. Vậy không có độ cao nào như thế.
:::

## Ghi chú lịch sử

**Làm bằng phép cộng.** Élie Cartan là con trai một người thợ rèn ở làng Dolomieu nước Pháp, và sau này, vào kỳ nghỉ, ông vẫn về giúp kéo bễ lò rèn. Trong một bài báo năm 1899 về một bài toán của Pfaff, ông đưa ra định nghĩa hình thức đầu tiên của dạng vi phân. Nhà sử học Victor Katz gọi định nghĩa ấy là "thuần túy ký hiệu": đó là những biểu thức làm từ $dx$, $dy$, $dz$ và các hàm hệ số bằng một số hữu hạn phép cộng và phép nhân. Ở đó không nói biểu thức làm gì với một bước đi. Kẻ ngồi chờ ở mỗi điểm là một cách đọc về sau cho cùng những ký hiệu ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Élie Joseph Cartan", MacTutor History of Mathematics.*
