---
title: Cánh cổng giữ đúng hai điều
form: 2
---

Ông Edmund trông cửa hàng đã ba mươi năm mới có dịp xê dịch chiếc tủ to nhất, và sau lưng tủ có một cánh cửa. Ông tự ái lắm. Ông vừa buôn bán vừa làm thợ khóa, xưa nay vẫn tin rằng trong nhà mình không có cánh cửa nào ông không quen mặt.

Sau cửa là một gian sảnh lát đá trắng, mặt sàn kẻ thành những ô vuông, mỗi cạnh dài đúng một bước. Dọc tường là một dãy cổng bằng đồng, cổng nào cũng ngân nga trong họng như ấm nước còn đang phân vân có nên sôi hay không. Ông Edmund đẩy một miếng gỗ vuông vào cổng thứ nhất, phía bên kia ra một miếng hình chữ nhật. Bánh xe vào cổng thứ hai thì ra thành hình bầu dục. Khối gỗ lập phương vào cổng thứ ba thì bẹp dí, bỏ vừa phong bì.

![Hình 1. Ba cánh cổng. Vật bên trái đi vào, vật bên phải đi ra.](figs/01-vi.svg)

Có được một gian sảnh như thế thì phải làm gì, ông Edmund biết ngay. Ông treo bảng: *Mỗi lần đẩy, một xu.*

Oliver muốn gửi hai mũi tên qua cổng, mà trong túi chỉ có một xu. Cậu lật đi lật lại đồng xu, biết đâu mặt sau còn một đồng nữa.

"Cháu buộc hai mũi tên vào nhau rồi đẩy một lần," cậu hỏi, "thì có giống đẩy từng cái không ạ?"

Ông Edmund không biết. Ông đặt đồng xu lên cân, cân hai lần, vẫn không biết. Có cổng thì giống, có cổng thì không, và một cánh cổng dùng được vào việc gì phần lớn là do chỗ ấy mà ra.

## Vật gì đi vào, vật gì đi ra

Trước mỗi cổng có một chiếc đinh đồng đóng xuống sàn, sau cổng cũng có một chiếc như vậy. Mũi tên nằm trên sàn, đuôi đặt vào đinh. Đầu mũi tên cách đinh mấy bước sang phải, mấy bước về phía trước, chỉ hai số ấy là đủ biết hết về mũi tên. Mũi tên $(3,2)$ đi ba bước sang phải và hai bước lên trước. Số âm nghĩa là sang trái hoặc lùi lại. Một dãy số như thế gọi là một **vector**. Mũi tên $(0,0)$ không dài chút nào, chỉ còn là chính chiếc đinh, và gọi là **vector không**, viết là $\mathbf 0$.

Cổng thứ nhất nhân đôi số thứ nhất và để yên số thứ hai. Ta gọi cổng này là $T$ và ghi cách làm việc của cổng trong một dòng:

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

Đây không phải chuyện may rủi. Oliver nhân đôi cả tổng $1+3$, Alice nhân đôi riêng $1$, nhân đôi riêng $3$ rồi mới cộng. Nhân đôi cả tổng hay nhân đôi từng phần thì cũng ra một số, bất kể là những số nào. Vậy với cổng này, cặp mũi tên nào cũng có:

$$T(\mathbf u+\mathbf v)=T(\mathbf u)+T(\mathbf v)$$

Đó là điều thứ nhất. Điều thứ hai nói về chuyện kéo dài. Lấy $\mathbf w=(2,1)$ và kéo dài gấp ba trước khi đẩy: $(6,3)$ đi vào, $(12,3)$ đi ra. Còn nếu đẩy $\mathbf w$ qua trước, được $(4,1)$, rồi mới kéo dài gấp ba thì cũng ra $(12,3)$. Gấp bảy, một nửa, hay nhân với $-1$ để mũi tên quay ngược lại, đều như thế cả. Với mọi số $c$:

$$T(c\,\mathbf u)=c\,T(\mathbf u)$$

![Hình 4. Điều thứ hai. Kéo dài gấp ba trước khi qua cổng hay sau khi qua cổng cũng được cùng một mũi tên.](figs/04-vi.svg)

Cổng nào giữ được cả hai điều, với mọi mũi tên và mọi số, thì gọi là một **ánh xạ tuyến tính**. Và đây là lúc việc làm ăn của ông Edmund gặp chuyện không vui. Alice đã trả tiền cho $\mathbf u$ và $\mathbf v$. Giờ có người muốn biết $5\mathbf u-2\mathbf v$ qua cổng sẽ thành gì. Cô không cần đến cổng nữa:

$$T(5\mathbf u-2\mathbf v)=5\,T(\mathbf u)-2\,T(\mathbf v)=5(2,2)-2(6,1)=(-2,8)$$

Mọi mũi tên kéo và ghép được từ $\mathbf u$ và $\mathbf v$, cô đều biết trước kết quả, mà chỉ tốn có hai xu. Hai điều kia dùng để làm việc ấy: trả tiền cho vài câu trả lời, những câu còn lại tính ra được.

## Cánh cổng đỏ

Cuối dãy có một cánh cổng màu đỏ. Đưa vật gì vào, cổng cũng đặt lại y nguyên vật ấy, chỉ xê sang phải một bước:

$$F(x,y)=(x+1,\ y)$$

Theo Oliver thì cả sảnh chỉ có cổng này là tử tế. Mấy cổng kia kéo bánh xe thành quả trứng, đè khối gỗ bẹp gí. Cổng đỏ chẳng bẻ cong, chẳng kéo giãn thứ gì, vậy nếu có cổng nào tuyến tính thì phải là cổng đỏ. Để chứng minh, cậu mượn ông Edmund một cái khay và không đặt gì lên đó. Cậu bưng cái không ấy đến bên đinh, rón rén sợ đổ, rồi đẩy qua. Ở phía bên kia, cái không nằm cách đinh một bước về bên phải.

::: {.verse}
**Cái Không trên khay**

| Cậu bưng khay trống rỗng,
| Đi thật khẽ, thật êm.
| Đẩy vào cánh cổng đỏ,
| Cái Không dịch sang bên.
|
| "Cái Không đâu có cẳng,
| Sao lại bước đi đâu?
| Cổng giữ hai điều hẹn
| Phải để yên từ đầu."
|
| Muốn thử một cánh cổng,
| Cứ gửi Không vào trong.
| Không mà ra cái khác,
| Cổng ấy trượt. Thế xong.
:::

Bài thơ nói có lý do hẳn hoi. Đem nhân một mũi tên bất kỳ với $0$ thì chỉ còn lại chiếc đinh. Nếu điều thứ hai đúng thì $T(\mathbf 0)=T(0\,\mathbf u)=0\,T(\mathbf u)=\mathbf 0$. Vậy ánh xạ tuyến tính bao giờ cũng đưa vector không về vector không. Cổng đỏ không làm được như thế.

Cổng đỏ sai cả điều thứ nhất, và nhìn vào là thấy tại sao. Mỗi lần đẩy thêm một bước. Đẩy hai lần thì thêm hai bước, còn đẩy cả bó một lần thì chỉ thêm một:

![Hình 5. Cổng đỏ với hai mũi tên của Oliver. Cộng sau khi qua cổng thì tới (6, 3), cộng trước thì chỉ tới (5, 3).](figs/05-vi.svg)

Một phép dời chỗ như vậy, hoặc một ánh xạ tuyến tính rồi dời thêm một đoạn, gọi là ánh xạ **affine**. Những ánh xạ này vẫn có ích, và ở truyện 6.7 sẽ có một ánh xạ dời cả ngôi làng. Nhưng lối tiêu một xu thay cho hai thì không áp dụng được. Ở trường, $y=2x+3$ là hàm số bậc nhất, và nhiều người tiện miệng gọi luôn là hàm tuyến tính. Đồ thị đúng là đường thẳng, nhưng số $3$ là một đoạn dời thêm, nên trong gian sảnh này đó chỉ là ánh xạ affine.

## Thêm hai cánh cổng thi trượt

Để yên vector không thì đã chắc là tuyến tính chưa? Oliver rút kinh nghiệm, gặp cổng nào cũng bưng khay ra thử, và cổng kế tiếp thi đỗ. Cái không đi vào, cái không đi ra, đúng chỗ đinh. Rồi Alice đặt ngang trước cổng một cái cán chổi thẳng băng và đẩy qua. Phía bên kia, cán chổi cong lên như một nụ cười.

![Hình 6. Cổng uốn cong để yên vector không, nhưng cán chổi thẳng đi vào thì đi ra thành cong.](figs/06-vi.svg)

Cổng này đẩy mọi thứ lên phía trước một đoạn bằng một phần tư bình phương của số thứ nhất: $B(x,y)=(x,\ y+x^2/4)$. Mũi tên $(2,0)$ đi ra thành $(2,1)$. Mũi tên dài gấp đôi, $(4,0)$, đáng lẽ phải ra $(4,2)$, vậy mà lại ra $(4,4)$. Thế là cái khay bắt được kẻ gian, nhưng không đủ để làm chứng cho người ngay.

Cán chổi thử được kỹ hơn. Trên một cái cán thẳng, muốn đi từ chỗ này sang chỗ khác ta chỉ việc thêm những đoạn dài ngắn của cùng một mũi tên. Ánh xạ tuyến tính biến chúng thành những đoạn dài ngắn của cùng một mũi tên khác. Vậy đường thẳng qua cổng vẫn là đường thẳng. Chỉ khi mũi tên ấy bị ép thành $\mathbf 0$ thì cả đường mới co lại thành một điểm. Những đường cùng phương đi ra cũng vẫn cùng phương.

Cánh cổng cuối cùng hay hờn dỗi. Mũi tên nào nằm dọc đúng hàng gạch bên phải hoặc bên trái đinh thì cổng cho qua nguyên vẹn. Còn lại cổng nuốt hết, chỉ trả về $\mathbf 0$. Kéo dài một mũi tên thì đang nằm dọc vẫn nằm dọc, đang chếch vẫn chếch, nên điều thứ hai đúng. Nhưng điều thứ nhất thì sai. Gửi từng cái, $(1,0)$ ra $(1,0)$, còn $(0,1)$ thì mất hút, cộng lại được $(1,0)$. Buộc hai cái vào nhau thành $(1,1)$ thì cổng nuốt cả bó. Vậy có cổng giữ được điều này mà bỏ điều kia, nên ta phải đòi đủ cả hai.

## Những cánh cổng thật thà ở ngoài gian sảnh

Hai điều kia chỉ nhắc đến cộng và kéo dài. Vì thế thứ gì cộng được, kéo dài được thì hỏi được, và ánh xạ loại này có cả ở những nơi chưa ai thấy bóng dáng mũi tên nào.

| Đi vào | Đi ra | Hai điều |
|---|---|---|
| Danh sách mua hàng | Hóa đơn | Giữ. Hai danh sách $11$ xu và $18$ xu gộp lại thành một danh sách $29$ xu |
| Danh sách mua hàng | Hóa đơn cộng $2$ xu tiền giao | Không giữ. Hai lần đặt trả $2$ xu hai lần, gộp một lần đặt chỉ trả một lần |
| Một đường cong | Độ dốc tại từng chỗ | Giữ. Độ dốc của tổng bằng tổng các độ dốc |
| Cạnh hình vuông | Diện tích | Không giữ. Hai cạnh $1$ và $1$ cho diện tích $1$ và $1$, còn cạnh $2$ cho diện tích $4$ |

Độ dốc ở đây chính là đạo hàm học ở trường, và lấy đạo hàm là một ánh xạ tuyến tính. Còn tiền giao hàng thì chẳng qua là cánh cổng đỏ đeo tạp dề.

## Con đường đã đi

![Hình 7. Những câu cần hỏi một cánh cổng. Câu đầu hỏi nhanh, nhưng chỉ hai điều kia mới quyết định.](figs/07-vi.svg)

Vậy là Oliver có câu trả lời. Nếu cổng tuyến tính thì buộc lại đẩy một lần cũng bằng đẩy hai lần. Ông Edmund sửa bảng thành *Mỗi lần đẩy, hai xu*, còn Alice lấy phấn viết xuống dưới:

::: {.verse}
**Hai điều**

| Cộng xong rồi mới đẩy qua,
| Đẩy xong mới cộng, cũng ra một bài.
| Kéo trong cổng, hoặc kéo ngoài,
| Dài ba vẫn đúng là dài gấp ba.
| Cổng dời một bước, loại ra:
| Số không mà cũng đi xa khỏi nhà.
| Cổng cong giữ gốc thật thà,
| Nhưng cây chổi thẳng hóa ra cong vòng.
| Một điều giữ được, chưa xong,
| Giữ hai điều trọn mới hòng gọi tên.
:::

Trong lúc ấy, Oliver dựng đứng cái ô trước cổng thứ ba, cánh cổng ép bẹp khối gỗ, rồi đẩy. Phía bên kia không thấy cái ô đâu. Chỉ có một dấu chấm. Một vật đi qua cổng mà ra thành số không thì đã đi đâu mất?

## Bí mật toán học

> **Ánh xạ tuyến tính.** Cho $V$ và $W$ là hai không gian vector. Ánh xạ $T:V\to W$ là **tuyến tính** nếu với mọi vector $\mathbf u,\mathbf v$ thuộc $V$ và mọi số $c$
>
> $$T(\mathbf u+\mathbf v)=T(\mathbf u)+T(\mathbf v)\qquad\text{và}\qquad T(c\,\mathbf u)=c\,T(\mathbf u).$$
>
> **Hệ quả.** $T(\mathbf 0)=\mathbf 0$ và $T(a\mathbf u+b\mathbf v)=a\,T(\mathbf u)+b\,T(\mathbf v)$. Nếu $S:W\to U$ cũng tuyến tính thì ánh xạ "làm $T$ trước, làm $S$ sau" là tuyến tính.
>
> **Ánh xạ affine.** Ánh xạ $\mathbf v\mapsto T(\mathbf v)+\mathbf b$, trong đó $T$ tuyến tính và $\mathbf b$ cố định. Ánh xạ này chỉ tuyến tính khi $\mathbf b=\mathbf 0$.

Đọc $T:V\to W$ là "$T$ nhận vật từ không gian $V$ và trả vật trong không gian $W$". Không gian vector là một tập hợp gồm những thứ cộng được với nhau và nhân được với số theo các quy tắc quen thuộc: mũi tên, dãy số, đường cong. Dấu $\mapsto$ đứng giữa vật đi vào và vật đi ra.

Từ điều thứ nhất suy ra được điều thứ hai cho các số nguyên và phân số, vì $3\mathbf u$ chính là $\mathbf u+\mathbf u+\mathbf u$. Với một số như $\sqrt2$ thì không suy ra được, nên định nghĩa đòi cả hai.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ánh xạ | Một vật vào cổng, một vật ra khỏi cổng | Nói cho rõ cái gì phụ thuộc cái gì |
| Điều thứ nhất | Hai lối đi gặp nhau ở $(8,3)$ | Đẩy cả tổng trong một lần |
| Điều thứ hai | Kéo dài gấp ba, trước cổng hay sau cổng | Biết một độ dài là biết mọi độ dài |
| Giữ vector không | Cái không đặt trên khay | Loại nhanh một cánh cổng |
| Đường thẳng vẫn thẳng | Cán chổi | Nhìn bằng mắt là thấy cổng gian |
| Ánh xạ affine | Mỗi lần đẩy lại thêm một bước | Phép dời chỗ, hóa đơn có tiền giao hàng |

## Thử nghĩ xem

1. Một cánh cổng biến $(1,2)$ thành $(5,0)$ và biến $(2,4)$ thành $(9,0)$. Không đẩy thêm lần nào, bạn có biết cổng này tuyến tính hay không?
2. Vì sao hóa đơn có tiền giao hàng sai cả hai điều? Người bán bánh phải làm gì để hóa đơn lại tuyến tính?
3. Cổng gương biến $(x,y)$ thành $(-x,y)$. Bàn tay phải đi vào thì đi ra thành bàn tay trái. Cổng này có tuyến tính không?

::: {.answers}
**Lời giải.** 1. Không tuyến tính. $(2,4)$ gấp đôi $(1,2)$, nên theo điều thứ hai phải ra $(10,0)$. 2. Mỗi lần đặt hàng lại cộng $2$ xu. Gộp hai lần đặt thì chỉ trả $2$ xu một lần chứ không phải hai lần, và mua gấp ba thì cũng không trả $2$ xu ba lần. Bỏ tiền giao hàng, hoặc tính gộp vào giá từng cái bánh, thì hóa đơn lại tuyến tính. 3. Có. Cổng chỉ đổi dấu số thứ nhất, mà số đối của một tổng bằng tổng các số đối. Ánh xạ tuyến tính không bắt buộc phải giữ hình dạng, cũng không bắt buộc phải giữ bên phải ra bên phải.
:::

## Ghi chú lịch sử

**Cuốn sách ra đời quá sớm.** Năm 1888, Giuseppe Peano, dạy học ở Turin, in một cuốn sách về cách tính toán với các đối tượng hình học. Trong một chương, ông liệt kê những quy tắc dành cho các vật cộng được với nhau và nhân được với số, mà không nói những vật ấy là gì. Ví dụ của ông có cả hàm số chứ không chỉ mũi tên. Ông cũng định nghĩa ánh xạ tuyến tính giữa hai hệ thống như thế, cách cộng chúng và cách thực hiện cái này sau cái kia. Các tác giả của trang sử toán học MacTutor viết rằng khó mà tin những trang ấy có từ năm 1888, và trong nhiều năm cuốn sách hầu như không gây được ảnh hưởng gì. Hai điều trên bảng của ông Edmund đã nằm sẵn trên giấy in, chỉ là ít người đọc đến.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Các không gian tuyến tính trừu tượng", kho tư liệu lịch sử toán học MacTutor.*

**Chữ cái dài trên mặt đường.** Một cuốn cẩm nang kẻ vạch đường của nước Anh dạy cách sơn chữ SLOW, nghĩa là "chậm lại". Chữ in hoa được phóng to, và khi cần thì kéo dài ra theo một trong hai cỡ: cao 1.600 mi-li-mét ở nơi giới hạn tốc độ từ 40 dặm một giờ trở xuống, và 2.800 mi-li-mét ở những đường chạy nhanh hơn. Ngồi trong xe, ta nhìn mặt đường rất chếch, cái gì trên đó trông cũng ngắn lại, nên chữ kéo dài thì trông lại gần như vừa. Chỉ kéo theo một chiều, đó đúng là công việc của cánh cổng thứ nhất.

*Nguồn: "Cẩm nang biển báo giao thông" của Anh, chương 5, Vạch kẻ đường, 2003, mục 22.2 và 22.45, Wikisource.*
