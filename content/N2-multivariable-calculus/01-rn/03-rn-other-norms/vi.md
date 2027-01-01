---
title: Con la đo đường kiểu gì
form: 2
quote: "Tôi chưa bao giờ cãi nhau với con la. Tôi chỉ có mặt ở đó lúc nó đúng."
by: "Bà Sevlumma, người vẽ bản đồ"
---

Trên bàn của trạm hải quan có ba tờ tính tiền, và cả ba đều tính cho cùng một con đường.

Tờ thứ nhất là của con quạ đưa thư. Nó bay từ giếng tới trạm và xin tiền công cho $5$ ô. Tờ thứ hai là của con la đã thồ hành. Con la đi giữa những bức tường đá, mà ở đó chỉ rẽ được sang đông, lên bắc, sang tây hoặc xuống nam. Nó đi $3$ ô sang đông, $4$ ô lên bắc, và xin tiền cho $7$ ô. Tờ thứ ba là của hai anh xúc tuyết. Một anh dọn phần đường phía đông, anh kia dọn phần đường phía bắc. Dọn một ô mất một giờ. Họ bắt đầu cùng lúc, và sau $4$ giờ thì cả hai phần đều sạch. Họ xin tiền cho $4$.

Viên hải quan có một cuốn sổ, trong đó mỗi con đường được đúng một ô trống để ghi độ dài, mà ông thì hễ thấy ô trống là phải điền. Ông cho mời bà Sevlumma, người vẽ bản đồ ở đây, người chỉ vẽ một vật sau khi đã đến đứng bên cạnh. Alice và Oliver đi cùng bà. Trong ba tờ giấy, tờ nào sai?

## Ba cái thước cho một chuyến đi

Alice đứng về phía con quạ. Người ta đã căng dây dọc con đường ấy, và dây dài $5$ ô. Oliver đứng về phía con la. Cậu bảo con la đã đi bằng chân tới tận nơi, còn sợi dây thì chui sao lọt bức tường. Về bức tường thì cậu đúng.

Hãy xem mỗi bên làm gì với chuyến đi $(3;4)$. Trước hết, số nào có dấu trừ thì bỏ dấu trừ đi. Sau đó

- con la cộng lại: $3+4=7$,
- con quạ bình phương, cộng, rồi lấy căn: $\sqrt{9+16}=5$,
- hai anh xúc tuyết lấy số lớn hơn: $4$.

![Hình 1. Cùng một con đường với con quạ, con la và hai anh xúc tuyết. Trước mặt ai cũng là chuyến đi (3; 4).](figs/01-vi.svg)

Cả ba cách đều dùng được cho những bộ số dài hơn. Tổng ấy gọi là **chuẩn 1**, viết là $\lVert\mathbf x\rVert_1$. Số lớn nhất gọi là **chuẩn max**, viết là $\lVert\mathbf x\rVert_\infty$. Độ dài của con quạ là **chuẩn Euclid** trong truyện trước, $\lVert\mathbf x\rVert$. Hai dấu nhỏ $1$ và $\infty$ chỉ là tên, không phải phép tính. Chúng đến từ cả một họ thước: nâng từng số lên lũy thừa $p$, cộng lại, rồi lấy căn bậc $p$. Với $p=1$ ta có con la, với $p=2$ ta có con quạ. Với $p=10$ con đường dài khoảng $4{,}02$, và $p$ càng lớn thì càng gần với hai anh xúc tuyết.

Đến đây chắc có người bảo vậy thì muốn đo sao cũng được. Không phải thế. Bà Sevlumma hỏi: cái thước phải làm được những gì thì ta mới được phép gọi câu trả lời của nó là độ dài? Viên hải quan vốn thích quy tắc, liền viết ra ba điều.

1. Đứng yên tại chỗ thì thước báo $0$, còn mọi chuyến đi khác thì thước báo nhiều hơn $0$.
2. Chuyến đi được nhân với số $c$ thì độ dài được nhân với $\lvert c\rvert$. Lượt về, với $c=-1$, dài bằng lượt đi.
3. Đường vòng không ngắn hơn: độ dài của $\mathbf x+\mathbf y$ nhiều nhất bằng độ dài của $\mathbf x$ cộng độ dài của $\mathbf y$.

Cái thước nào giữ cả ba điều thì được gọi là một **chuẩn**. Con quạ giữ đủ, truyện trước đã mất công chỉ ra điều đó. Với con la, chỉ cần xem từng hướng một: $\lvert x+y\rvert$ nhiều nhất là $\lvert x\rvert+\lvert y\rvert$, và cộng mọi hướng lại thì vẫn thế. Với hai anh xúc tuyết, mỗi con số của cả chuyến đi nhiều nhất bằng số lớn nhất của chặng đầu cộng số lớn nhất của chặng sau. Vậy số lớn nhất trong chúng cũng thế.

Chẳng ai gian lận. Ba tờ tính tiền là ba cái thước thật thà.

## Hai cái thước nói dối

Oliver thấy thước cũng có thể tự chế được, và trước bữa trưa cậu đã chế xong hai cái.

Cái thứ nhất chỉ đếm số ô phía đông. Dùng rất nhanh. Nhưng từ $(4;2)$ đi thẳng lên bắc tới trạm hải quan thì thước báo $0$, và viên hải quan, người từng đi bộ đúng quãng ấy, nghĩ tới hai đầu gối của mình. Cái thước này phạm điều thứ nhất. Nó không phân biệt được hai nơi khác nhau.

Cái thứ hai là thước của con quạ nhưng bỏ dấu căn. "Lấy căn là khâu khó nhất," Oliver nói, "mà đường dài hơn thì số vẫn lớn hơn." Đúng thế thật. Với cả con đường, thước báo $9+16=25$. Bây giờ ta nghỉ chân ở chính giữa, sau chuyến đi $(1{,}5;2)$. Với mỗi nửa đường, thước báo $2{,}25+4=6{,}25$, và cả hai nửa cộng lại là $12{,}5$.

![Hình 2. Cái thước bỏ dấu căn. Chỉ cần nghỉ chân ở giữa, con đường ngắn đi một nửa, và điều thứ ba bị phạm.](figs/02-vi.svg)

Theo cái thước này, con đường nào cũng ngắn lại nếu giữa đường ta dừng chân. Trong vùng có quán ăn trên ván trượt tên là Đường Tắt, và chủ quán đã mười một năm đi tìm một chỗ mà lối đi qua phòng ăn của ông ngắn hơn đường thẳng. Tình cờ ông đang ngồi ở bàn bên. Ông mua ngay cái thước, chẳng hỏi giá.

## Cách đây một

Làm sao cho thấy cả một cái thước trên một tờ giấy? Hãy đứng ở $(0;0)$ và đánh dấu mọi nơi cách đây nhiều nhất là $1$.

| Nơi | Con la | Con quạ | Hai anh xúc tuyết |
|---|---:|---:|---:|
| $(1;0)$ | $1$ | $1$ | $1$ |
| $(0{,}6;0{,}8)$ | $1{,}4$ | $1$ | $0{,}8$ |
| $(0{,}5;0{,}5)$ | $1$ | khoảng $0{,}71$ | $0{,}5$ |
| $(1;1)$ | $2$ | khoảng $1{,}41$ | $1$ |

Với con quạ, những nơi ấy lấp đầy một hình tròn. Với con la, chúng lấp đầy một hình vuông đứng trên một đỉnh. Chẳng hạn giữa đông và bắc, mép của nó gồm những nơi có $x+y=1$, và đó là đoạn thẳng từ $(1;0)$ tới $(0;1)$. Với hai anh xúc tuyết, cả hai số đều được phép lớn tới $1$, và hình vuông nằm ngay ngắn. Hình này được gọi là **hình cầu đơn vị** của chuẩn, dù nó có góc nhọn đi nữa.

![Hình 3. Mọi nơi cách đây nhiều nhất là một, theo con la, con quạ và hai anh xúc tuyết. Bốn nơi được đánh dấu là bốn nơi trong bảng; vòng rỗng là nơi quá xa.](figs/03-vi.svg)

::: {.verse}
**Ba tờ tính tiền**

| Quạ bay, đếm được có năm,
| La đi đếm bảy, chẳng nhầm bước chân.
| Hai anh xúc tuyết phân trần:
| "Bốn giờ hai đứa xong phần cả hai."
| Cãi nhau đến tận ban mai,
| Vẽ nơi cách một, chẳng ai giống mình:
| Một tròn, hai chiếc vuông xinh,
| Chiếc nghiêng, chiếc thẳng, tâm mình ở trong.
:::

Trên hình có thể nhìn ra các quy tắc. Theo điều thứ hai, hình trông từ phía bên kia cũng y như vậy: có nơi $\mathbf x$ thì cũng có $-\mathbf x$. Theo điều thứ ba, hình không có chỗ lõm. Nếu hai nơi cách đây nhiều nhất là $1$, thì nơi chính giữa chúng cách đây nhiều nhất là $\frac12+\frac12=1$. Vì thế không cái thước thật thà nào có hình ngôi sao.

Trong không gian có ba con số, và cũng ba cách tính ấy cho ta ba khối đặc.

![Hình 4. Cách đây một trong không gian: khối tám mặt cho tổng, khối cầu cho con quạ, khối lập phương cho số lớn nhất.](figs/04-vi.svg)

Vậy nên lấy thước nào? Hãy hỏi xem con số ấy dùng để làm gì.

| Thước | Trả lời câu hỏi | Nên dùng khi |
|---|---|---|
| Tổng | Tất cả là bao nhiêu? | Phần nào cũng phải trả tiền, như hàng của bốn con la |
| Euclid | Sợi dây dài bao nhiêu? | Không hướng nào đặc biệt hơn hướng nào |
| Số lớn nhất | Chỗ tệ nhất tệ đến đâu? | Từng phần một phải nằm trong mức cho phép |

Hãy xoay bản đồ cho tới khi con đường nằm thẳng về phía đông, và chuyến đi $(3;4)$ trở thành $(5;0)$. Con quạ vẫn nói $5$. Con la bây giờ cũng nói $5$, nếu các bức tường cũng xoay theo. Trong ba cái thước, chỉ thước của con quạ không để ý tới việc bản đồ nằm thế nào trên bàn.

## Cãi nhau được đến đâu?

Ba cái thước nói ba con số khác nhau. Nhưng chúng không thể nói bừa. Viên hải quan viết ba con số thành một hàng, sau cùng thêm hai lần số nhỏ nhất:

$$4\le5\le7\le2\cdot4.$$

Với bộ số $\mathbf x$ nào có $n$ số, ta cũng có

$$\lVert\mathbf x\rVert_\infty\le\lVert\mathbf x\rVert\le\lVert\mathbf x\rVert_1\le n\,\lVert\mathbf x\rVert_\infty.$$

Thứ nhất, bình phương của số lớn nhất là một trong các bình phương nằm dưới dấu căn của con quạ. Thứ hai, đem tổng của con la bình phương lên thì được đủ các bình phương của con quạ, lại thêm những tích không nhỏ hơn $0$. Thứ ba, mỗi số trong $n$ số nhiều nhất bằng số lớn nhất.

![Hình 5. Hình vuông của con la nằm trong hình tròn của con quạ, hình tròn nằm trong hình vuông ngay ngắn, và hình này nằm trong hình vuông của con la cho khoảng cách hai.](figs/05-vi.svg)

Trên hình, mỗi hình nằm gọn trong hình kế tiếp. Bây giờ giả sử có người đi mỗi lúc một gần trạm hải quan hơn. Đây là những chuyến đi còn lại trước mặt người ấy:

| Còn phải đi | Hai anh xúc tuyết | Con quạ | Con la |
|---|---:|---:|---:|
| $(3;4)$ | $4$ | $5$ | $7$ |
| $(1;1)$ | $1$ | khoảng $1{,}41$ | $2$ |
| $(0{,}5;0)$ | $0{,}5$ | $0{,}5$ | $0{,}5$ |
| $(0{,}1;0{,}1)$ | $0{,}1$ | khoảng $0{,}14$ | $0{,}2$ |

Nếu một cột tiến về $0$ thì hai cột kia cũng phải tiến về $0$, vì số ở cột này nhiều nhất gấp đôi số ở cột khác. Vậy ba cái thước cãi nhau về chữ "bao xa", nhưng đồng ý với nhau về chữ "mỗi lúc một gần". Ai muốn chứng tỏ một thứ đang tới gần thì cứ lấy cái thước nào làm nhanh nhất.

Điều này không chỉ đúng cho ba cái thước. Với hai chuẩn bất kỳ trên $\mathbb R^n$, tức là trên các bộ $n$ số, có một số $C$ sao cho chuẩn này không bao giờ quá $C$ lần chuẩn kia, và ngược lại. Ta gọi hai chuẩn như thế là **tương đương**. Một nửa điều này ta tự thấy được. Gọi một chuẩn là $N$, và đi tới $\mathbf x$ theo từng hướng một. Theo điều thứ hai và thứ ba, $N(\mathbf x)$ nhiều nhất là $\lvert x_1\rvert N(\mathbf e_1)+\dots+\lvert x_n\rvert N(\mathbf e_n)$, trong đó $\mathbf e_1$ là chuyến đi có số $1$ ở vị trí đầu và số $0$ ở các vị trí khác, rồi cứ thế tiếp tục. Vậy không chuẩn nào lớn hơn một số lần cố định chuẩn của con la. Còn việc nó cũng không thể nhỏ tùy ý so với chuẩn của con la thì ở đây ta tạm tin. Cuốn sổ tay toán chứng minh điều ấy bằng định lý nói rằng vô số điểm trong một cái hộp thì phải chen chúc ở đâu đó.

Số $C$ phụ thuộc vào $n$. Nếu một nghìn con la mỗi con chở thêm một bao, thì số lớn nhất là $1$, chuẩn Euclid khoảng $31{,}6$, còn tổng là $1000$. Và ở nơi số hướng là vô tận thì định lý không còn đúng. Một đụn tuyết dọc theo bức tường có độ cao ở mỗi điểm, nên nó là một bộ số dài vô tận. Giả sử tại điểm $x$, với $x$ từ $0$ đến $1$, tuyết cao $x^k$. Chỗ cao nhất luôn là $1$. Toàn bộ lượng tuyết, tức là diện tích dưới đường cong, là $\frac1{k+1}$: với $k=1$ là $\frac12$, với $k=4$ là $\frac15$, với $k=20$ là $\frac1{21}$. Theo cái thước "toàn bộ lượng tuyết", đụn tuyết mỗi lúc một gần với không có gì. Theo cái thước "chỗ cao nhất", nó chẳng nhúc nhích.

![Hình 6. Ba đụn tuyết cao bằng nhau. Lượng tuyết trong đó mỗi lúc một ít.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ ba tờ tính tiền tới một ý nghĩa chung của chữ gần. Câu hỏi "con số này để làm gì?" chọn ra cái thước.](figs/07-vi.svg)

Viên hải quan kẻ thêm hai ô trống vào sổ và trả tiền cho cả ba. Bên dưới tờ thứ ba, tờ giấy hơi ẩm, giáo sư Abel viết:

::: {.verse}
**Cái thước thật thà**

| Đứng yên thì thước báo không,
| Rời đi một bước, số trong thước đầy.
| Nhân đôi chuyến, số nhân ngay,
| Đường về cũng chỉ dài tày đường đi.
| Đường vòng chớ tưởng hơn gì,
| Thước nào khen ngắn, thước thì nói sai.
| Ba thầy cãi chuyện ngắn dài,
| Đến khi gần sát, chẳng ai cãi mình.
:::

Có ai đó đã đặt đĩa súp lên bản đồ của bà Sevlumma, tấm bản đồ bằng vải, và bây giờ trên đó có một vết tròn. Bà đem về nhà giặt. Vải ướt phơi trên dây thì bị kéo lệch sang một bên, và mọi mũi tên trên đó cũng bị kéo theo. Một cú kéo như thế có thể làm một mũi tên dài thêm bao nhiêu?

## Bí mật toán học

> **Chuẩn** trên $\mathbb R^n$: một quy tắc $N$ cho mỗi bộ số $\mathbf x$ một con số, sao cho với mọi $\mathbf x$, $\mathbf y$ và mọi số $c$
>
> 1. $N(\mathbf x)\ge0$, và $N(\mathbf x)=0$ chỉ khi $\mathbf x=\mathbf 0$;
> 2. $N(c\,\mathbf x)=\lvert c\rvert\,N(\mathbf x)$;
> 3. $N(\mathbf x+\mathbf y)\le N(\mathbf x)+N(\mathbf y)$ (bất đẳng thức tam giác).
>
> Khoảng cách giữa $\mathbf p$ và $\mathbf q$ theo chuẩn này là $N(\mathbf q-\mathbf p)$.
>
> **Chuẩn 1:** $\lVert\mathbf x\rVert_1=\lvert x_1\rvert+\dots+\lvert x_n\rvert$. **Chuẩn max:** $\lVert\mathbf x\rVert_\infty=\max(\lvert x_1\rvert,\dots,\lvert x_n\rvert)$.
>
> **Hình cầu đơn vị** của $N$: tập hợp mọi $\mathbf x$ có $N(\mathbf x)\le1$.
>
> **So sánh:** $\lVert\mathbf x\rVert_\infty\le\lVert\mathbf x\rVert\le\lVert\mathbf x\rVert_1\le n\,\lVert\mathbf x\rVert_\infty$.
>
> **Mọi chuẩn trên $\mathbb R^n$ đều tương đương:** với hai chuẩn $N$ và $M$ có các số $c>0$ và $C>0$ sao cho $c\,M(\mathbf x)\le N(\mathbf x)\le C\,M(\mathbf x)$ với mọi $\mathbf x$.

Hai vạch trong $\lvert c\rvert$ là giá trị tuyệt đối, tức là bỏ dấu trừ, còn $\max$ nghĩa là "số lớn nhất trong". Dấu $\infty$ đọc là "vô cực". Ở dòng cuối, hai số $c$ và $C$ không phụ thuộc vào $\mathbf x$, nhưng có thể phụ thuộc vào hai chuẩn và vào $n$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuẩn | Ba tờ tính tiền cho một con đường | Đo bằng cái thước giữ ba quy tắc |
| Cái thước nói dối | Chủ quán mua cái thước bỏ dấu căn | Hiểu mỗi quy tắc để làm gì |
| Hình cầu đơn vị | Hình tròn, hình vuông đứng trên đỉnh, hình vuông ngay ngắn | Nhìn cả một chuẩn trong một lần |
| So sánh các chuẩn | Hình này nằm trong hình kia | Biết rằng chữ "mỗi lúc một gần" có chung một nghĩa |
| Chuẩn tương đương | Ba cột cùng tiến về $0$ | Chọn chuẩn nào làm cho việc ngắn lại |
| Vô tận hướng | Đụn tuyết mỏng dần mà vẫn cao | Biết định lý dừng ở đâu |

## Thử nghĩ xem

1. Hãy đo $(2;-1;0;2)$ bằng ba cái thước và thử lại phép so sánh.
2. Trên một sườn dốc, một bước sang đông tốn sức gấp đôi một bước lên bắc, và hai người chia việc như hai anh xúc tuyết. Vậy cái thước là số lớn hơn trong hai số $2\lvert x\rvert$ và $\lvert y\rvert$. Đó có phải một chuẩn không, và hình cầu đơn vị của nó trông thế nào?
3. Có chuyến đi nào mà con la, con quạ và hai anh xúc tuyết cùng nói một con số không?

::: {.answers}
**Lời giải.** 1. Số lớn nhất là $2$, chuẩn Euclid là $\sqrt{4+1+0+4}=3$, tổng là $5$. Đúng là $2\le3\le5\le4\cdot2$. 2. Phải. Đó là cái thước của hai anh xúc tuyết sau khi nhân đôi số thứ nhất, và việc nhân đôi không làm hỏng quy tắc nào. Hình cầu đơn vị là hình chữ nhật ngay ngắn, từ $-\frac12$ đến $\frac12$ theo hướng đông và từ $-1$ đến $1$ theo hướng bắc. 3. Có, mọi chuyến đi thẳng theo một hướng, chẳng hạn $(0;4)$. Hễ có hai số khác $0$ thì tổng đã lớn hơn số lớn nhất.
:::

## Ghi chú lịch sử

**Cùng một con số, gọi bằng một cái tên.** Trong luận án năm 1906 ở Paris, Maurice Fréchet tìm xem mọi ý niệm về khoảng cách có điểm gì chung. Ông muốn nói về điểm, về đường cong và về hàm số bằng cùng một lời, nên ông chỉ đòi khoảng cách giữ vài quy tắc. Tên "không gian metric" cho một tập hợp như thế không phải do ông đặt mà đến từ Felix Hausdorff sau này. Những điều viên hải quan viết vào sổ trong truyện cũng là một danh sách thuộc loại ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Maurice René Fréchet", MacTutor History of Mathematics.*

**Những hình không có chỗ lõm.** Từ khoảng năm 1890, Hermann Minkowski dùng hình để trả lời những câu hỏi về số nguyên, và ông gọi việc ấy là hình học của các số. Phần đầu cuốn sách của ông về đề tài này ra mắt năm 1896. Từ đó ông đi tới chỗ nghiên cứu những khối không có chỗ lõm vì chính chúng. Đó là những khối mà trong truyện này ta gọi là "cách đây một".

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hermann Minkowski", MacTutor History of Mathematics.*
