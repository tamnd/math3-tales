---
title: Canh trong ba cái bát
form: 2
quote: "Hỏi bốn hướng thì cả bốn hướng đều giữ được canh. Tớ không hiểu người ta còn đòi hỏi gì ở một cái bát nữa."
by: "Oliver, đang quỳ gối lau sàn"
---

Canh là canh đậu lăng, dép là chiếc dép trái, còn cái bát thì được coi là vô can cho đến khi có người đem nó ra đo.

Bác giữ nhà gỗ đẽo bát vào mùa đông, lúc chẳng có khách nào để mời canh. Cái nào cũng bắt đầu từ một tấm gỗ tròn. Dưới đáy bát, bác ghi công thức dùng để đẽo, lỡ mất cái nào thì đẽo lại được đúng cái ấy. Tối hôm đó trên giá có ba cái. Chúng cùng cỡ, cùng loại gỗ, và công thức chỉ khác nhau con số ở giữa.

Lấy điểm $(0;\ 0)$ ở giữa bát, $x$ tính về phía đông, $y$ tính về phía bắc, công thức cho biết mặt gỗ cao hơn hay thấp hơn điểm giữa bao nhiêu. Miệng bát cách điểm giữa một khoảng bằng $1$.

$$x^2+xy+y^2,\qquad x^2+3xy+y^2,\qquad x^2+2xy+y^2.$$

Ở giữa mỗi cái bát, một mảnh ván nhỏ sẽ nằm ngang. Mọi độ dốc ở đó đều bằng $0$, giống như ở bốn nơi trên bản đồ ngọn núi trong truyện trước. Điều cần biết là quanh điểm giữa, mặt gỗ đi lên hay đi xuống. Bát thứ nhất giữ được canh. Bát thứ hai trút hết canh vào chiếc dép. Bát thứ ba thì nhỏ giọt.

## Mỗi hướng một bước

Oliver tin chắc mình đã thử đủ cả ba. Từ điểm giữa, cậu đưa ngón tay thẳng về đông, tây, nam hoặc bắc, và ở bát nào mặt gỗ cũng đi lên. Alice cầm ba công thức, tính thêm hai hướng nằm xen giữa.

| Nơi | (1; 0) đông | (0; 1) bắc | (1; 1) đông bắc | (1; −1) đông nam |
|---|---:|---:|---:|---:|
| Bát thứ nhất | 1 | 1 | 3 | 1 |
| Bát thứ hai | 1 | 1 | 5 | −1 |
| Bát thứ ba | 1 | 1 | 4 | 0 |

Chẳng hạn với bát thứ hai và hướng đông nam, ta có $1^2+3\cdot1\cdot(-1)+(-1)^2=-1$. Các hướng ngược lại không cần thêm cột. Khi cả $x$ và $y$ cùng đổi dấu thì $x^2$, $xy$ và $y^2$ vẫn như cũ, nên hướng tây nam có đúng những con số của hướng đông bắc. Hai điểm $(1;\ 1)$ và $(1;\ -1)$ nằm hơi ra ngoài miệng bát, nhưng không sao: ở đây ta chỉ cần biết dấu, mà lát nữa sẽ thấy dấu không đổi suốt dọc một hướng.

Hai cột đầu là những hướng Oliver đã thử, và ở đó ba cái bát giống hệt nhau. Cột cuối mới nói hết sự thật: về phía đông nam, bát thứ hai đi xuống. Canh đã theo lối ấy mà chảy.

![Hình 1. Ba cái bát trong không gian, bên dưới là bản đồ đường mức của chúng. Hãy nhìn góc dưới bên phải của mỗi bản đồ, đó là hướng đông nam.](figs/01-vi.svg)

Điểm giữa của bát thứ hai là chỗ thấp nhất đối với người đi từ tây sang đông, và là chỗ cao nhất đối với người đi từ tây bắc xuống đông nam. Hai người có thể gặp nhau ở đó, nói ngược nhau, mà cả hai đều đúng.

![Hình 2. Hai lần đi qua điểm giữa của bát thứ hai, mỗi bên dài 1.](figs/02-vi.svg)

::: {.verse}
**Cái bát phân trần**

| Đông, tây, nam, bắc cậu dò,
| Bốn bên đều vững, chẳng lo canh tràn.
| Nhưng canh chẳng học la bàn,
| Tìm ra một lối, chảy lan xuống nền.
| Hướng đông nam, cậu bỏ quên,
| Cho nên dép ướt, đôi bên ngậm ngùi.
:::

## Một đường tròn là đủ

Bốn hướng chưa đủ thì bao nhiêu mới đủ? Có vô số hướng, mà mỗi hướng lại có vô số điểm. May là các công thức này có một thói quen giúp được ta. Số hạng nào cũng gồm hai chữ nhân với nhau: hai chữ $x$, hai chữ $y$, hoặc mỗi thứ một chữ. Đi xa gấp đôi theo cùng một hướng thì cả hai chữ đều gấp đôi, nên số hạng nào cũng lớn gấp $4$ lần. Đi xa gấp ba thì gấp $9$ lần, và đi xa gấp $t$ lần thì gấp $t^2$ lần.

Mà $t^2$ không bao giờ âm. Vậy theo một hướng cố định, độ cao giữ nguyên dấu từ điểm giữa ra đến miệng bát. Cái bát không thể mới đầu đi lên rồi đổi ý. Mỗi hướng chỉ cần hỏi tại một điểm, và tiện nhất là hỏi trên một đường tròn quanh điểm giữa.

![Hình 3. Độ cao trên đường tròn bán kính 1, đi một vòng từ hướng đông về lại hướng đông. Đường nào luôn nằm phía trên số 0?](figs/03-vi.svg)

Bây giờ cả cái bát hiện ra thành một đường cong, và có thể tính được giá trị thấp nhất, cao nhất của nó. Trên đường tròn này $x^2+y^2=1$, nên bát thứ nhất có độ cao $1+xy$. Theo hướng ứng với góc $u$ thì $x=\cos u$, $y=\sin u$, vậy $xy=\cos u\sin u=\frac12\sin2u$ nằm trong khoảng từ $-\frac12$ đến $\frac12$.

| Bát | Độ cao trên đường tròn | Thấp nhất | Cao nhất |
|---|---|---:|---:|
| Thứ nhất | $1+xy$ | 0,5 | 1,5 |
| Thứ hai | $1+3xy$ | −0,5 | 2,5 |
| Thứ ba | $1+2xy$ | 0 | 2 |

Trên đường tròn, bát thứ nhất chỉ có giá trị dương. Bát thứ hai có cả hai dấu. Bát thứ ba xuống tới $0$ rồi lại lên.

Đường cong của bát thứ nhất còn cho biết thêm một điều. Giá trị thấp nhất là $0{,}5$, nên ở cách điểm giữa một khoảng $r$, mặt gỗ cao ít nhất $0{,}5\,r^2$, dù đi theo hướng nào. Truyện sau sẽ cần đến điều này. Ở đó mặt đất là một cái bát cộng thêm một sai số nhỏ, và con số này cho biết sai số được phép lớn đến đâu.

## Trong mỗi bát có hai hình vuông

Vẽ đường cong cho từng cái bát thì lâu. Alice muốn tìm trong công thức một thứ cho thấy dấu ngay lập tức. Về dấu thì cô biết chắc một điều: bình phương không bao giờ âm. Vậy cô thử ghép các mảnh của $x^2+xy+y^2$ thành hình vuông.

![Hình 4. Phần tư để trắng của hình vuông y² đã được lắp vào góc hình vuông lớn. Còn lại ba phần tư.](figs/04-vi.svg)

Hình vuông lớn có cạnh $x+\frac12y$. Trong đó có $x^2$, hai dải $\frac12xy$ và một góc $\frac14y^2$. Cái góc ấy lấy từ $y^2$, nên $y^2$ còn lại $\frac34y^2$. Với hai bát kia cô cũng làm như vậy, lấy cạnh là $x+\frac32y$ và $x+y$:

$$\begin{aligned}
x^2+xy+y^2&=\bigl(x+\tfrac12y\bigr)^2+\tfrac34y^2,\\
x^2+3xy+y^2&=\bigl(x+\tfrac32y\bigr)^2-\tfrac54y^2,\\
x^2+2xy+y^2&=(x+y)^2.
\end{aligned}$$

Giờ thì đọc ra được rồi. Ở dòng đầu, hai bình phương cộng với nhau, và tổng chỉ bằng $0$ khi cả hai bằng $0$. Lúc ấy $y=0$, kéo theo $x=0$. Vậy ra khỏi điểm giữa thì độ cao luôn dương.

Ở dòng thứ hai, hai bình phương chống lại nhau. Khi $y=0$ thì chỉ còn bình phương thứ nhất, và độ cao dương. Nhưng cũng có thể làm cho bình phương thứ nhất biến mất. Tại $(3;\ -2)$ nó bằng $(3-3)^2=0$, và độ cao là $-\frac54\cdot4=-5$. Nơi này nằm ngoài miệng bát, nhưng hướng ấy trong bát cũng có, mà dấu thì chỉ phụ thuộc vào hướng.

Ở dòng thứ ba chỉ có một bình phương. Nó bằng $0$ dọc cả đường $y=-x$. Bát này có một cái rãnh nằm ngang từ tây bắc sang đông nam, canh cứ thong thả theo rãnh mà ra, rồi nhỏ giọt ở miệng bát.

## Bốn hình dạng

Hãy úp cái bát thứ nhất xuống. Mọi độ cao đổi dấu, và cái bát thành cái mũ. Thế là có bốn hình dạng, cái nào bác giữ nhà gỗ cũng tìm được việc cho. Bát thứ nhất trở lại giá. Bát thứ hai, bác lật ngửa rồi lật úp, thấy kiểu nào cũng ra cùng một thứ: cái yên. Bát thứ ba thành một khúc máng nước dưới mái nhà.

![Hình 5. Bốn hình dạng, và dấu của độ cao quanh điểm giữa.](figs/05-vi.svg)

Ở trường, một công thức mà số hạng nào cũng gồm đúng hai chữ nhân với nhau gọi là **dạng toàn phương**. Các hình dạng trên có tên như sau.

| Hình dạng | Giá trị ở ngoài điểm giữa | Tên gọi |
|---|---|---|
| Cái bát | toàn số dương | xác định dương |
| Cái mũ | toàn số âm | xác định âm |
| Cái yên | có cả số dương và số âm | không xác định dấu |
| Máng nước | chỉ một dấu, nhưng có chỗ bằng 0 | nửa xác định, không phải xác định |

Cũng có thể biết hình dạng mà chẳng cần vẽ gì. Viết dạng toàn phương thành $ax^2+2bxy+cy^2$. Ta gọi con số ở giữa là $2b$, vì số hạng ấy được cắt thành hai dải bằng nhau, mỗi dải là $bxy$. Nếu $a$ khác $0$ thì vẫn cách ghép hình vuông ấy cho ta

$$ax^2+2bxy+cy^2=a\Bigl(x+\frac bay\Bigr)^2+\frac{ac-b^2}a\,y^2.$$

Có hai bình phương, đứng trước chúng là $a$ và $\frac{ac-b^2}a$. Nếu $ac-b^2$ dương thì hai số này cùng dấu với $a$: $a>0$ là cái bát, $a<0$ là cái mũ. Nếu $ac-b^2$ âm thì hai số trái dấu, và đó là cái yên. Nếu $ac-b^2=0$ thì một bình phương biến mất, chỉ còn máng nước, mà máng cũng có thể úp ngược.

Với ba cái bát, $a=c=1$, còn $b$ bằng một nửa con số ở giữa:

| Bát | $b$ | $ac-b^2$ | Hình dạng |
|---|---:|---:|---|
| Thứ nhất | $\frac12$ | $\frac34$ | cái bát |
| Thứ hai | $\frac32$ | $-\frac54$ | cái yên |
| Thứ ba | $1$ | $0$ | máng nước |

Còn nếu $a=0$? Khi đó $ac$ cũng bằng $0$, và $ac-b^2=-b^2$. Nếu $b$ khác $0$ thì dạng toàn phương là $y(2bx+cy)$. Giữ $y>0$ cố định, biểu thức trong ngoặc dương với một số $x$ và âm với một số $x$ khác, nên đó là cái yên, đúng như dấu đã báo. Nếu cả $b$ cũng bằng $0$ thì chỉ còn $cy^2$: một cái máng nước, hoặc chẳng còn gì.

Số $ac-b^2$ rất dễ nhớ. Đặt $a$ và $c$ lên đường chéo chính của một ma trận, đặt $b$ vào hai chỗ còn lại, thì $ac-b^2$ chính là định thức của ma trận ấy (Quyển A1):

$$\begin{pmatrix}a&b\\b&c\end{pmatrix}.$$

## Con đường đã đi

![Hình 6. Từ một chỗ nằm ngang đến hai cái dấu.](figs/06-vi.svg)

Bác giữ nhà gỗ giặt chiếc dép, và ước gì có một cái bát mà miệng cao đều khắp vòng. Giáo sư Abel, từ lúc canh tràn vẫn ngồi co cả hai chân trên ghế, bảo ông muốn nói về núi thì hơn. Tấm ván cong ở Chương 6 đi theo mặt đất gần một điểm bằng ba phần: độ cao, các độ dốc, rồi những số hạng gồm hai chữ. Ở chỗ ván nằm ngang, các độ dốc bằng $0$, chỉ còn độ cao và một dạng toàn phương. Vậy gần chỗ ấy, ngọn núi là cái bát, cái mũ, cái yên hoặc máng nước, cộng thêm một sai số nhỏ. Nhưng sai số lớn đến đâu thì cái mũ không còn là cái mũ nữa?

## Bí mật toán học

> **Dạng toàn phương:** $Q(\mathbf h)=\mathbf h^{\mathsf T}S\mathbf h$ với $S$ là ma trận đối xứng. Khi có hai ẩn, $\mathbf h=(h,k)$, đó là $ah^2+2bhk+ck^2$.
>
> **Các loại:** $Q$ xác định dương nếu $Q(\mathbf h)>0$ với mọi $\mathbf h\ne\mathbf 0$, xác định âm nếu $Q(\mathbf h)<0$ với mọi $\mathbf h\neq\mathbf 0$, không xác định dấu nếu có cả giá trị dương và giá trị âm, nửa xác định nếu có ít nhất một trong hai dấu không bao giờ xuất hiện. Dạng xác định cũng là nửa xác định.
>
> **Tiêu chuẩn cho hai ẩn:** nếu $ac-b^2>0$ thì $Q$ xác định dương khi $a>0$ và xác định âm khi $a<0$. Nếu $ac-b^2<0$ thì $Q$ không xác định dấu. Nếu $ac-b^2=0$ thì $Q$ chỉ là nửa xác định: nó không xác định dương, cũng không xác định âm.
>
> **Chặn dưới:** nếu $Q$ xác định dương thì có số $m>0$ sao cho $Q(\mathbf h)\ge m\lVert\mathbf h\rVert^2$ với mọi $\mathbf h$.

Thay cho "không xác định dấu", nhiều sách viết gọn là "không xác định". Ký hiệu $\mathbf h^{\mathsf T}$ là bước đi $\mathbf h$ viết thành một hàng, còn $\lVert\mathbf h\rVert$ là độ dài của nó. Số $m$ là điểm thấp nhất của đường cong trong Hình 3, và cũng là trị riêng nhỏ nhất của $S$ (Quyển A1, Chương 12). Đường cong nào như thế cũng có điểm thấp nhất, kể cả khi nhiều ẩn hơn: điều này ta tạm tin cho đến truyện thứ năm. Khi có nhiều ẩn, ta ghép nhiều bình phương hơn. Lấy các ô vuông ở góc trên bên trái của $S$: ô có một hàng, ô có hai hàng, và cứ thế. Định thức của chúng gọi là các định thức con chính góc trái. $Q$ xác định dương khi và chỉ khi các định thức ấy đều dương. Với dạng xác định âm, dấu của chúng lần lượt là $-,+,-$ và cứ thế đổi. Với hai ẩn, lý do đã có trong truyện; với nhiều ẩn hơn, ở đây ta tạm tin.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dạng toàn phương | Công thức dưới đáy bát | Mô tả mặt đất gần một chỗ nằm ngang |
| $Q(t\mathbf h)=t^2Q(\mathbf h)$ | Cái bát không đổi ý | Chỉ cần hỏi trên một đường tròn |
| Hai bình phương | Hoặc cộng nhau, hoặc chống nhau | Thấy dấu theo mọi hướng |
| $a$ và $ac-b^2$ | Cái nhãn dán trên giá | Gọi tên hình dạng mà không cần vẽ |
| $Q\ge m\lVert\mathbf h\rVert^2$ | Điểm thấp nhất của đường cong | Biết sai số được phép lớn đến đâu |

## Thử nghĩ xem

1. $2x^2+4xy+5y^2$ có hình dạng gì? Hãy viết nó bằng hai bình phương.
2. $x^2+4xy+y^2$ có hình dạng gì, và canh chảy về hướng nào?
3. Nếu $c$ âm thì $ax^2+2bxy+cy^2$ có thể là cái bát không?

::: {.answers}
**Lời giải.** 1. Ở đây $a=2$, $b=2$, $c=5$ và $ac-b^2=6$, nên đó là cái bát: $2(x+y)^2+3y^2$. 2. $ac-b^2=1-4=-3$, đó là cái yên. Canh chảy về phía đông nam và tây bắc: tại $(1;\ -1)$ độ cao là $1-4+1=-2$. 3. Không thể. Tại $(0;\ 1)$ độ cao là $c$, đã thấp hơn điểm giữa.
:::

## Ghi chú lịch sử

**Một định luật được bảo là dễ.** Mỗi cái bát của ta có thể viết bằng các bình phương theo nhiều cách. Các bình phương ấy phải độc lập: không dấu ngoặc nào ghép được từ những dấu ngoặc khác, nên $2(x+y)^2-(x+y)^2$ không được tính. Năm 1852, James Joseph Sylvester nhận xét rằng cách nào cũng cho cùng số dấu cộng và cùng số dấu trừ. Ngày nay đó là định luật quán tính mang tên ông. Ông viết rằng điều này chứng minh dễ thôi, nhưng một năm sau mới đưa ra chứng minh. Trước ông đã có người đi qua lối ấy: chứng minh của Carl Jacobi mãi đến năm 1857 mới được in, khi ông đã mất, còn Bernhard Riemann được nghe định luật này trong bài giảng của Gauss năm 1846. Vậy cái yên vẫn là cái yên, dù ghép hình vuông kiểu nào.

*Nguồn: É. Ghys và A. Ranicki, "Signatures in algebra, topology and dynamics", 2015, arXiv 1512.09258.*
