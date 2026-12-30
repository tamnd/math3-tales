---
title: Cánh cổng giữ đúng hai điều
form: 2
quote: "Người ta đặt tôi lên khay rồi đẩy qua cổng, thế là tôi lệch sang phải một bước. Tôi có định đi đâu đâu."
by: "Cái Không, trên khay"
---

Ông Edmund trông cửa hàng đã ba mươi năm mới có dịp xê dịch chiếc tủ to nhất, và sau lưng tủ có một cánh cửa. Ông tự ái lắm. Ông vừa buôn bán vừa làm thợ khóa, xưa nay vẫn tin rằng trong nhà mình không có cánh cửa nào ông không quen mặt.

Sau cửa là một gian sảnh lát đá trắng, mặt sàn kẻ thành những ô vuông, mỗi cạnh dài đúng một bước. Dọc tường là một dãy cổng bằng đồng, cổng nào cũng ngân nga trong họng như ấm nước còn đang phân vân có nên sôi hay không. Ông Edmund đẩy một miếng gỗ vuông vào cổng thứ nhất, phía bên kia ra một miếng hình chữ nhật. Bánh xe vào cổng thứ hai thì ra thành hình bầu dục. Khối gỗ lập phương vào cổng thứ ba thì bẹp dí, bỏ vừa phong bì.

![Hình 1. Ba cánh cổng. Vật bên trái đi vào, vật bên phải đi ra.](figs/01-vi.svg)

Có được một gian sảnh như thế thì phải làm gì, ông Edmund biết ngay. Ông treo bảng: *Mỗi lần đẩy, một xu.*

Chiều nào cửa hàng cũng có hai bạn nhỏ: cậu Oliver cái gì cũng thử, cô bé Alice cái gì cũng vẽ lại. Oliver muốn gửi hai mũi tên qua cổng, mà trong túi chỉ có một xu. Cậu lật đi lật lại đồng xu, biết đâu mặt sau còn một đồng nữa.

"Cháu buộc hai mũi tên vào nhau rồi đẩy một lần," cậu hỏi, "thì có giống đẩy từng cái không ạ?"

Ông Edmund không biết. Ông đặt đồng xu lên cân, cân hai lần, vẫn không biết. Rồi sẽ thấy có cổng thì giống, có cổng lại khác, và cổng dùng được vào việc gì, phần lớn tùy ở câu trả lời.

## Vật gì đi vào, vật gì đi ra

Trước mỗi cổng có một chiếc đinh đồng đóng xuống sàn, sau cổng cũng có một chiếc như vậy. Mũi tên nằm trên sàn, đuôi đặt vào đinh. Đầu mũi tên cách đinh mấy bước sang phải, mấy bước về phía trước, chỉ hai số ấy là đủ biết hết về mũi tên. Mũi tên $(3,2)$ đi ba bước sang phải và hai bước lên trước. Số âm nghĩa là sang trái hoặc lùi lại. Một bộ số như thế gọi là một **vector**. Mũi tên $(0,0)$ có độ dài bằng $0$, chỉ còn là chính chiếc đinh, và gọi là **vector** $\mathbf 0$.

Cổng thứ nhất nhân đôi số thứ nhất và để yên số thứ hai. Trong truyện này ta gọi cổng ấy là $T$ và ghi cách làm việc của cổng trong một dòng. (Ở các truyện sau, đang xét cổng nào thì chữ $T$ chỉ cổng ấy.)

$$T(x,y)=(2x,\ y)$$

Trong ngoặc bên trái là vật đi vào, sau dấu bằng là vật đi ra.

| Đi vào | Đi ra |
|---|---|
| $(3,2)$ | $(6,2)$ |
| $(-1,4)$ | $(-2,4)$ |
| $(0,3)$ | $(0,3)$ |
| $(0,0)$ | $(0,0)$ |

![Hình 2. Cổng kéo giãn. Mũi tên nào cũng giữ nguyên chiều cao, còn chiều ngang dài gấp đôi.](figs/02-vi.svg)

Quy tắc nào với mỗi vật đi vào cho ra đúng một vật thì gọi là một **ánh xạ**. Tất cả những vật được phép đi vào họp thành **tập nguồn**, còn không gian chứa các kết quả là **không gian đích**. Hai bên không nhất thiết phải giống nhau. Cổng thứ ba nhận những vật khối có ba kích thước và trả lại những vật phẳng chỉ có hai.

## Hai mũi tên, một lần đẩy

Hai mũi tên của Oliver là $\mathbf u=(1,2)$ và $\mathbf v=(3,1)$. Muốn cộng hai mũi tên, ta đặt đuôi mũi tên sau vào đầu mũi tên trước. Tính bằng số thì cộng số thứ nhất với số thứ nhất, số thứ hai với số thứ hai. Oliver buộc hai mũi tên lại, được $\mathbf u+\mathbf v=(4,3)$, rồi tiêu mất đồng xu. Phía bên kia ra $(8,3)$.

Alice có hai xu nên làm đàng hoàng từng bước. Cô đẩy $\mathbf u$ qua, được $(2,2)$. Cô đẩy $\mathbf v$ qua, được $(6,1)$. Rồi cô nối hai kết quả lại ở phía bên kia, và đầu mũi tên cũng dừng ở $(8,3)$.

![Hình 3. Hai lối đi, một chỗ đến. Oliver cộng rồi đẩy. Alice đẩy rồi cộng.](figs/03-vi.svg)

Đây không phải chuyện may rủi. Oliver nhân đôi cả tổng $1+3$, Alice nhân đôi riêng $1$, nhân đôi riêng $3$ rồi mới cộng. Nhân đôi cả tổng hay nhân đôi từng phần thì cũng ra cùng một kết quả, số nào cũng vậy. Thế nên qua cổng này, cặp mũi tên nào cũng có:

$$T(\mathbf u+\mathbf v)=T(\mathbf u)+T(\mathbf v)$$

Đó là điều thứ nhất. Điều thứ hai nói về chuyện kéo giãn. Lấy $\mathbf w=(2,1)$ và kéo giãn gấp ba trước khi đẩy: $(6,3)$ đi vào, $(12,3)$ đi ra. Còn nếu đẩy $\mathbf w$ qua trước, được $(4,1)$, rồi mới kéo giãn gấp ba thì cũng ra $(12,3)$. Gấp bảy, một nửa, hay nhân với $-1$ để mũi tên quay ngược lại, đều như thế cả. Với mọi số $c$:

$$T(c\,\mathbf u)=c\,T(\mathbf u)$$

![Hình 4. Điều thứ hai. Kéo giãn gấp ba trước khi qua cổng hay sau khi qua cổng cũng được cùng một mũi tên.](figs/04-vi.svg)

Cổng nào giữ được cả hai điều, với mọi mũi tên và mọi số, thì gọi là một **ánh xạ tuyến tính**. Và đây là lúc việc làm ăn của ông Edmund gặp chuyện không vui. Alice đã trả tiền cho $\mathbf u$ và $\mathbf v$. Giờ có người muốn biết $5\mathbf u-2\mathbf v$ qua cổng sẽ thành gì. Cô không cần đến cổng nữa:

$$T(5\mathbf u-2\mathbf v)=5\,T(\mathbf u)-2\,T(\mathbf v)=5(2,2)-2(6,1)=(-2,8)$$

Mọi mũi tên kéo giãn và ghép được từ $\mathbf u$ và $\mathbf v$, cô đều biết trước kết quả, mà chỉ tốn có hai xu. Trên mặt sàn này thì đó là tất cả các mũi tên, vì $\mathbf u$ và $\mathbf v$ không nằm trên cùng một đường thẳng. Hai điều kia được việc là ở chỗ ấy: trả tiền cho vài câu trả lời, bao nhiêu câu còn lại cứ thế mà tính.

## Cánh cổng đỏ

Cuối dãy có một cánh cổng màu đỏ. Đưa vật gì vào, cổng cũng đặt lại y nguyên vật ấy, chỉ xê sang phải một bước:

$$F(x,y)=(x+1,\ y)$$

Theo Oliver thì cả sảnh chỉ có cổng này là tử tế. Mấy cổng kia kéo bánh xe thành quả trứng, đè khối gỗ bẹp dí. Cổng đỏ chẳng bẻ cong, chẳng kéo giãn thứ gì, vậy nếu có cổng nào tuyến tính thì phải là cổng đỏ. Để chứng minh, cậu mượn ông Edmund một cái khay và không đặt gì lên đó. Cậu bưng cái không ấy đến bên đinh rồi đẩy qua. Từ phía bên kia, Alice gọi sang: cái không nằm cách đinh một bước về bên phải.

::: {.verse}
**Cái Không trên khay**

| Cậu bưng khay trống rỗng,
| Giữ chặt kẻo Không rơi.
| Đẩy vào cánh cổng đỏ,
| Không bước ra dạo chơi.
|
| "Cái Không đâu có cẳng,
| Sao chẳng chịu nằm yên?
| Cổng đã giữ hai điều
| Thì chỗ Không giữ nguyên."
|
| Muốn thử một cánh cổng,
| Cứ gửi Không vào trong.
| Không mà sang chỗ khác
| Thì cổng trượt, khỏi mong.
:::

Bài thơ nói có lý do hẳn hoi. Đem nhân một mũi tên bất kỳ với $0$ thì chỉ còn lại chiếc đinh. Nếu điều thứ hai đúng thì $T(\mathbf 0)=T(0\,\mathbf u)=0\,T(\mathbf u)=\mathbf 0$. Vậy ánh xạ tuyến tính bao giờ cũng đưa vector $\mathbf 0$ về vector $\mathbf 0$. Cổng đỏ thì đưa sang chỗ khác.

Cổng đỏ sai cả điều thứ nhất. Hai mũi tên của Oliver ra thành $F(1,2)=(2,2)$ và $F(3,1)=(4,1)$, cộng lại là $(6,3)$. Còn cả bó $(4,3)$ thì ra thành $(5,3)$. Mỗi lần đẩy thêm một bước, nên đẩy hai lần thì thêm hai bước, đẩy cả bó một lần thì chỉ thêm một:

![Hình 5. Cổng đỏ với hai mũi tên của Oliver. Cộng sau khi qua cổng thì tới (6, 3), cộng trước thì chỉ tới (5, 3).](figs/05-vi.svg)

Một phép dời chỗ như vậy, hoặc một ánh xạ tuyến tính rồi dời thêm một đoạn, gọi là ánh xạ **afin**. Những ánh xạ này vẫn có ích, và ở truyện 6.7 sẽ có một ánh xạ dời cả ngôi làng. Nhưng qua những cổng này thì đừng mong một xu làm được việc của hai xu. Ở trường, $y=2x+3$ là hàm số bậc nhất, và nhiều người tiện miệng gọi luôn là hàm tuyến tính. Đồ thị đúng là đường thẳng, nhưng số $3$ là một đoạn dời thêm, nên trong gian sảnh này đó chỉ là ánh xạ afin.

## Thêm hai cánh cổng thi trượt

Để yên vector $\mathbf 0$ thì đã chắc là tuyến tính chưa? Oliver rút kinh nghiệm, gặp cổng nào cũng bưng khay ra thử, và cổng kế tiếp thi đỗ. Cái không đi vào, cái không đi ra, đúng chỗ đinh. Rồi Alice đặt ngang trước cổng một cái cán chổi thẳng băng và đẩy qua. Phía bên kia, cán chổi cong lên như một nụ cười.

![Hình 6. Cổng uốn cong để yên vector 0, nhưng cán chổi thẳng đi vào thì đi ra thành cong.](figs/06-vi.svg)

Cổng này đẩy mọi thứ lên phía trước một đoạn bằng một phần tư bình phương của số thứ nhất: $B(x,y)=(x,\ y+x^2/4)$. Mũi tên $(2,0)$ đi ra thành $(2,1)$. Mũi tên dài gấp đôi, $(4,0)$, đáng lẽ phải ra $(4,2)$, vậy mà lại ra $(4,4)$. Vậy cổng nào làm vector $\mathbf 0$ xê dịch thì chắc chắn không tuyến tính, còn cổng để yên vector $\mathbf 0$ vẫn có thể sai hai điều kia.

Cán chổi thử được kỹ hơn, vì qua ánh xạ tuyến tính thì đường thẳng vẫn thẳng. Đặt cán chổi đi qua ba chỗ $(0,1)$, $(1,2)$ và $(2,3)$. Men theo cán, từ chỗ này sang chỗ kế tiếp, lần nào ta cũng bước đúng một mũi tên $(1,1)$. Cổng kéo giãn đưa ba chỗ ấy tới $(0,1)$, $(2,2)$ và $(4,3)$. Bây giờ lần nào cũng bước đúng một mũi tên $(2,1)$, tức là $T(1,1)$, đúng như điều thứ nhất. Đi nửa bước trên cán thì theo điều thứ hai, sau cổng cũng là nửa bước $(2,1)$. Đi bao xa cũng vẫn theo một hướng ấy, nên cả cán chổi ra nằm trên một đường thẳng. Chỉ có một ngoại lệ: nếu mũi tên dọc theo cán ra thành $\mathbf 0$ thì cả cái cán co lại thành một điểm. Những đường thẳng song song, nếu không co lại như thế, đi ra cũng vẫn song song.

Cánh cổng cuối cùng hay hờn dỗi. Mũi tên nào nằm dọc đúng hàng gạch bên phải hoặc bên trái đinh thì cổng cho qua nguyên vẹn. Những mũi tên khác thì cổng nuốt hết, chỉ trả về $\mathbf 0$. Kéo giãn một mũi tên thì đang nằm dọc vẫn nằm dọc, đang chếch vẫn chếch, nên điều thứ hai đúng. Nhưng điều thứ nhất thì sai. Gửi từng cái, $(1,0)$ ra $(1,0)$, còn $(0,1)$ thì mất hút, cộng lại được $(1,0)$. Buộc hai cái vào nhau thành $(1,1)$ thì cổng nuốt cả bó. Vậy có cổng giữ được điều này mà bỏ điều kia, nên ta phải đòi đủ cả hai.

## Những cánh cổng thật thà ở ngoài gian sảnh

Hai điều kia chỉ nhắc đến cộng và kéo giãn. Vì thế thứ gì cộng được, nhân lên được thì đều đem hai điều ấy ra hỏi được, và ánh xạ loại này có cả ở những nơi chưa ai thấy bóng dáng mũi tên nào. Hai dòng đầu trong bảng lấy ngay ở nhà bên cạnh, nơi ông làm bánh nhận danh sách mua hàng rồi tính ra hóa đơn.

| Đi vào | Đi ra | Hai điều |
|---|---|---|
| Danh sách mua hàng | Hóa đơn | Giữ. Hai danh sách $11$ xu và $18$ xu gộp lại thành một danh sách $29$ xu |
| Danh sách mua hàng | Hóa đơn cộng $2$ xu tiền giao | Không giữ. Hai lần đặt trả $2$ xu hai lần, gộp một lần đặt chỉ trả một lần |
| Một đường cong | Độ dốc tại từng chỗ | Giữ. Độ dốc của tổng bằng tổng các độ dốc |
| Cạnh hình vuông | Diện tích | Không giữ. Hai cạnh $1$ và $1$ cho diện tích $1$ và $1$, còn cạnh $2$ cho diện tích $4$ |

Độ dốc của đường cong tại một chỗ cho biết ở đó đường lên dốc bao nhiêu: sang phải một bước thì lên mấy bước. Ở trường, độ dốc ấy gọi là đạo hàm, và lấy đạo hàm là một ánh xạ tuyến tính. Còn tiền giao hàng thì giống cánh cổng đỏ: mỗi lần đẩy lại cộng thêm một lần, bất kể trong bó có bao nhiêu thứ.

## Con đường đã đi

![Hình 7. Những câu cần hỏi một cánh cổng. Câu đầu hỏi nhanh, nhưng chỉ hai điều kia mới quyết định.](figs/07-vi.svg)

Vậy là Oliver có câu trả lời. Nếu cổng tuyến tính thì buộc lại đẩy một lần cũng bằng đẩy hai lần. Ông Edmund sửa bảng thành *Mỗi lần đẩy, hai xu*, còn Alice lấy phấn viết xuống dưới:

::: {.verse}
**Cổng tuyến tính**

| Buộc vào rồi đẩy một lần,
| Hay đem đẩy lẻ, cộng dần với nhau,
| Cũng ra một chỗ, khác đâu.
| Có đem kéo giãn, trước sau cũng bằng.
| Cổng dời một bước, được chăng?
| Cái Không đứng đó bỗng văng ra ngoài.
| Cổng cong thi đỗ một bài,
| Đến khi gặp chổi, chổi dài cong veo.
| Một điều thôi, cổng chớ reo:
| Đủ hai điều mới được đeo tên này.
:::

Trong lúc ấy, Oliver dựng đứng cái ô trước cổng thứ ba, cánh cổng ép bẹp khối gỗ, rồi đẩy. Phía bên kia không thấy cái ô đâu. Chỉ có một dấu chấm. Một vật qua cổng chỉ còn là $\mathbf 0$ thì đã đi đâu mất?

## Bí mật toán học

> **Ánh xạ tuyến tính.** Cho $V$ và $W$ là hai không gian vector. Ánh xạ $T:V\to W$ là **tuyến tính** nếu với mọi vector $\mathbf u,\mathbf v$ thuộc $V$ và mọi số $c$
>
> $$T(\mathbf u+\mathbf v)=T(\mathbf u)+T(\mathbf v)\qquad\text{và}\qquad T(c\,\mathbf u)=c\,T(\mathbf u).$$
>
> **Hệ quả.** $T(\mathbf 0)=\mathbf 0$ và $T(a\mathbf u+b\mathbf v)=a\,T(\mathbf u)+b\,T(\mathbf v)$. Nếu $S:W\to U$ cũng tuyến tính thì ánh xạ "làm $T$ trước, làm $S$ sau" là tuyến tính.
>
> **Ánh xạ afin.** Ánh xạ $\mathbf v\mapsto T(\mathbf v)+\mathbf b$, trong đó $T$ tuyến tính và $\mathbf b$ cố định. Ánh xạ này chỉ tuyến tính khi $\mathbf b=\mathbf 0$.

Đọc $T:V\to W$ là "$T$ nhận vật từ không gian $V$ và trả vật trong không gian $W$". Không gian vector là một tập hợp gồm những thứ cộng được với nhau và nhân được với số theo các quy tắc quen thuộc: mũi tên, bộ số, đường cong. Dấu $\mapsto$ đứng giữa vật đi vào và vật đi ra.

Từ điều thứ nhất suy ra được điều thứ hai cho các số nguyên, vì $3\mathbf u$ chính là $\mathbf u+\mathbf u+\mathbf u$. Với phân số cũng suy ra được: hai nửa của $\mathbf u$ ghép lại thành $\mathbf u$, nên hai lần $T(\frac12\mathbf u)$ là $T(\mathbf u)$, và $T(\frac12\mathbf u)$ phải bằng nửa $T(\mathbf u)$. Nhưng $\sqrt2$ không phải là phân số, cộng những phần bằng nhau kiểu ấy thì không tới được. Vì vậy định nghĩa đòi cả hai điều.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ánh xạ | Một vật vào cổng, một vật ra khỏi cổng | Nói cho rõ cái gì phụ thuộc cái gì |
| Điều thứ nhất | Hai lối đi gặp nhau ở $(8,3)$ | Đẩy cả tổng trong một lần |
| Điều thứ hai | Kéo giãn gấp ba, trước cổng hay sau cổng | Biết một độ dài là biết mọi độ dài |
| Để yên vector $\mathbf 0$ | Cái không đặt trên khay | Loại nhanh một cánh cổng |
| Đường thẳng vẫn thẳng | Cán chổi | Nhìn bằng mắt là thấy cổng gian |
| Ánh xạ afin | Mỗi lần đẩy lại thêm một bước | Phép dời chỗ, hóa đơn có tiền giao hàng |

## Thử nghĩ xem

1. Một cánh cổng biến $(1,2)$ thành $(5,0)$ và biến $(2,4)$ thành $(9,0)$. Không đẩy thêm lần nào, bạn có biết cổng này tuyến tính hay không?
2. Vì sao hóa đơn có tiền giao hàng sai cả hai điều? Ông làm bánh phải làm gì để hóa đơn lại tuyến tính?
3. Cổng gương biến $(x,y)$ thành $(-x,y)$. Bàn tay phải đi vào thì đi ra thành bàn tay trái. Cổng này có tuyến tính không?

::: {.answers}
**Lời giải.** 1. Không tuyến tính. $(2,4)$ gấp đôi $(1,2)$, nên theo điều thứ hai phải ra $(10,0)$. 2. Mỗi lần đặt hàng lại cộng $2$ xu. Gộp hai lần đặt thì chỉ trả $2$ xu một lần chứ không phải hai lần, và mua gấp ba thì cũng không trả $2$ xu ba lần. Bỏ tiền giao hàng, hoặc tính gộp vào giá từng cái bánh, thì hóa đơn lại tuyến tính. 3. Có. Cổng chỉ đổi dấu số thứ nhất, mà số đối của một tổng bằng tổng các số đối. Ánh xạ tuyến tính không bắt buộc phải giữ hình dạng, cũng không bắt buộc phải giữ bên phải ra bên phải.
:::

## Ghi chú lịch sử

**Cuốn sách ra đời quá sớm.** Năm 1888, Giuseppe Peano, dạy học ở Turin, in một cuốn sách về cách tính toán với các đối tượng hình học. Trong một chương, ông liệt kê những quy tắc dành cho các vật cộng được với nhau và nhân được với số, mà không nói những vật ấy là gì. Ví dụ của ông có cả hàm số chứ không chỉ mũi tên. Ông cũng định nghĩa ánh xạ tuyến tính giữa hai hệ thống như thế, cách cộng chúng và cách thực hiện cái này sau cái kia. Các tác giả của trang sử toán học MacTutor viết rằng khó mà tin những trang ấy có từ năm 1888, và trong nhiều năm cuốn sách hầu như không gây được ảnh hưởng gì. Hai điều trên bảng của ông Edmund đã nằm sẵn trên giấy in, chỉ là ít người đọc đến.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Các không gian tuyến tính trừu tượng", kho tư liệu lịch sử toán học MacTutor.*

**Chữ cái dài trên mặt đường.** Một cuốn cẩm nang kẻ vạch đường của nước Anh dạy cách sơn chữ SLOW, nghĩa là "chậm lại". Chữ in hoa được phóng to, và khi cần thì kéo giãn ra theo một trong hai cỡ: cao 1600 mi-li-mét ở nơi giới hạn tốc độ từ 40 dặm một giờ trở xuống, và 2800 mi-li-mét ở những đường chạy nhanh hơn. Ngồi trong xe, ta nhìn mặt đường rất chếch, cái gì trên đó trông cũng ngắn lại, nên chữ kéo dài thì trông lại gần như vừa. Chỉ kéo theo một chiều, đó đúng là công việc của cánh cổng thứ nhất.

*Nguồn: "Cẩm nang biển báo giao thông" của Anh, chương 5, Vạch kẻ đường, 2003, mục 22.2 và 22.45, Wikisource.*
