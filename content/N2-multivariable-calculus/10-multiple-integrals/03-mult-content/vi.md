---
title: Cái mép chẳng nặng gì
form: 2
quote: "Tôi có một sợi dây, một cái đinh, và chẳng có gì phải thắc mắc."
by: "Người thợ nề xây căn phòng tròn, trước hôm lợp mái"
---

Người thợ nề xây căn phòng thứ ba có một sợi dây mà không có thước. Ông đóng một cái đinh xuống đất, buộc mình vào đinh bằng sợi dây dài một mét, rồi sợi dây giữ ông lại ở đâu thì ông xây tường ở đó. Thế là sàn phòng hình tròn. Sau cánh cửa gỗ sồi uốn cong, chỗ nào tuyết cũng dày một mét, phẳng như mặt bàn, và đáng lẽ đây phải là đống tuyết dễ tính nhất trong kho. Vậy mà ông bán sữa chưa bao giờ biết phải trả bao nhiêu sữa cho căn phòng này.

"Ở giữa phòng, hộp của tôi vừa khít," ông nói. "Nhưng ở sát tường, cái hộp nào cũng nửa nằm trong tuyết, nửa nằm trong đá, thế là trên hóa đơn lại có chữ 'khoảng chừng'."

Oliver đề nghị dùng hộp tròn. Cậu mang mấy cái lon sữa ra, rồi cậu và ông bán sữa ngồi trên bậc cửa đẩy các lon sát vào nhau và ngắm những lỗ hổng ở giữa. Lỗ hổng nào cũng có mép cong, mà bây giờ lại nhiều lỗ hơn trước.

Cô bé Alice không đụng đến hộp, cô đổi cái sàn. Cô vẽ quanh phòng một hình vuông, mỗi cạnh hai mét, với cái đinh của người thợ nề ở chính giữa, tức là chỗ $(0;\ 0)$. Trong phòng, tuyết cao $1$ mét. Ở bốn góc hình vuông, nơi không có phòng cũng chẳng có tuyết, chiều cao là $0$. Bây giờ đó là một đống tuyết trên sàn vuông, và với sàn vuông thì cô có lưới.

![Hình 1. Căn phòng tròn trong hình vuông mà Alice vẽ quanh phòng, và bản đồ nhìn từ trên. Trong hình tròn, chiều cao là 1 mét, bên ngoài là 0.](figs/01-vi.svg)

Có điều đống tuyết này không còn hiền nữa. Trong căn phòng xanh, chiều cao không nhảy bậc, nhờ vậy Alice mới hứa được rằng khi lưới mịn, hai cái nắp của mỗi ô sẽ gần sát nhau. Còn ở đây, đến bức tường là chiều cao nhảy hẳn một mét. Lấy một ô có mép sàn chạy qua. Chiều cao nhỏ nhất trong ô là $0$, chiều cao lớn nhất là $1$. Dù ô chỉ bằng một bông tuyết, nhỏ nhất vẫn là $0$ và lớn nhất vẫn là $1$. Khe hở ở các ô ấy nhất định không chịu thấp xuống, vậy tổng dưới và tổng trên sẽ ra sao? Bạn cứ đoán trước khi đọc tiếp.

## Đếm các ô ở mép

Hai bạn đếm. Lưới có $4$ dải trên mỗi mét chia hình vuông thành $64$ ô, mỗi ô có diện tích $\frac1{16}$. Trong số đó, $32$ ô nằm trọn trong phòng, và mép sàn chạy qua $28$ ô. Vậy tổng dưới là $\frac{32}{16}=2$ mét khối, còn tổng trên là $\frac{32+28}{16}=3{,}75$. Bảng sau cho thấy điều gì xảy ra khi lưới mịn hơn.

| Số dải trên mỗi mét | Ô bên trong | Ô ở mép | Tổng dưới và tổng trên | Diện tích các ô ở mép |
|---:|---:|---:|---|---:|
| 2 | 4 | 12 | 1 và 4 | 3 |
| 4 | 32 | 28 | 2 và 3,75 | 1,75 |
| 16 | 732 | 124 | 2,859 và 3,344 | 0,484 |
| 128 | 50 920 | 1020 | 3,108 và 3,170 | 0,062 |

![Hình 2. Cùng một cái sàn với 4 dải và với 16 dải trên mỗi mét. Các ô xanh nằm trọn trong phòng. Mép sàn chạy qua các ô màu cam.](figs/02-vi.svg)

Khe hở vẫn cao một mét, đúng như Alice lo. Nhưng phần sàn dưới các khe hở thì mỗi lúc một ít. Ô ở mép nhiều lên, đồng thời lại nhỏ đi nhanh hơn, đến mức gom tất cả lại cũng gần như chẳng còn gì.

![Hình 3. Các mảnh nằm giữa hai cái nắp, với 4 dải và với 16 dải trên mỗi mét. Ở cả hai hình, mảnh nào cũng cao 1 mét, chỉ có phần sàn bên dưới hẹp lại.](figs/03-vi.svg)

Có phải lúc nào cũng như vậy không? Hãy cho một con kiến bò dọc theo mép sàn, từ chỗ nằm thẳng về đông của cái đinh đến chỗ nằm thẳng về bắc. Trên một phần tư vòng này, kiến luôn đi về phía tây và phía bắc, không bao giờ quay lại. Kiến chỉ sang ô mới khi bò qua một đường kẻ của lưới. Với $k$ dải trên mỗi mét, ở giữa có $k-1$ đường kẻ theo mỗi hướng, và kiến bò qua mỗi đường đúng một lần. Vậy kiến ghé không quá $1+2(k-1)=2k-1$ ô. Cả mép sàn gồm bốn phần như thế, nên có chưa tới $8k$ ô, mỗi ô có diện tích $\frac1{k^2}$:

$$8k\cdot\frac1{k^2}=\frac8k$$

Với một nghìn dải trên mỗi mét, tất cả các ô ở mép gộp lại còn nhỏ hơn một tấm bưu thiếp.

![Hình 4. Một phần tư mép sàn với 8 dải trên mỗi mét. Tại mỗi chấm trong 14 chấm, kiến sang một ô mới, nên kiến ghé 15 ô.](figs/04-vi.svg)

Toán học có tên cho những tập như cái mép này. Ta nói một tập hợp **có thể tích bằng 0** nếu với mỗi lượng cho phép $\varepsilon$, dù nhỏ đến đâu, ta phủ kín được tập ấy bằng *hữu hạn* cái hộp có tổng thể tích nhỏ hơn $\varepsilon$. Trên sàn, hộp là những ô phẳng, và thể tích là diện tích của ô. Vậy thể tích của mép căn phòng tròn bằng 0, khe hở giữa hai tổng nhỏ bao nhiêu tùy ý, và ta tính được thể tích chính xác của căn phòng. Tuyết cao $1$ mét nên thể tích ấy có cùng con số với diện tích sàn, con số bạn đã gặp ở trường: $\pi\approx3{,}14$. Căn phòng chứa $\pi$ mét khối tuyết, và ông bán sữa nợ thung lũng $314$ ly sữa.

## Mép sàn là của ai?

Ông cầm bút chì lên rồi lại đặt xuống. Tuyết nằm đúng trên mép thì tính cho phòng hay cho tường? Ông không muốn trả tiền cho một bức tường. Oliver xung phong đi lấy cái mép về để mọi người xem được bao nhiêu. Cậu quét dọc theo chân tường, rất cẩn thận, không lấy một hạt nào ở phía trong. Khi cậu trở ra, xẻng trống trơn. Ông bán sữa ngắm cả hai mặt xẻng rồi ghi: *Mép sàn, 0 ly.*

::: {.verse}
**Hóa đơn cho cái mép**

| Cậu men theo mép tường tròn,
| Quét đi quét lại, xẻng còn trống trơn.
| Mép này đem biếu mèo vờn,
| Ăn xong mèo chẳng béo hơn chút nào.
:::

Các tổng cũng nói giống cái xẻng. Giả sử đúng trên mép, tuyết cao hẳn $5$ mét. Chỉ những hộp ở các ô mép mới biết chuyện đó. Với lưới $128$ dải, tổng trên tăng thêm $4\cdot0{,}062\approx0{,}25$, và với lưới mịn hơn thì tăng mỗi lúc một ít, dần về $0$. Chiều cao trên một tập có thể tích bằng 0 không bao giờ làm tích phân thay đổi, miễn là chiều cao ấy bị chặn.

## Những tấm ván dọc đường cong

Không phải phòng nào cũng do một người thợ cầm dây xây nên. Giả sử có một cái mép đi theo đường cong $y=x^2$, từ $x=0$ đến $x=1$. Chia phần sàn bên dưới thành $n$ dải bằng nhau. Trong mỗi dải, đặt lên đường cong một tấm ván, từ chỗ thấp nhất đến chỗ cao nhất của đường cong trong dải ấy. Ván nào cũng rộng $\frac1n$. Bây giờ đẩy ngang các tấm ván vào cùng một cột. Mỗi tấm bắt đầu đúng ở độ cao mà tấm trước kết thúc, nên các tấm lấp kín cột từ $0$ đến $1$, không hở chỗ nào. Tổng diện tích của các tấm là $\frac1n$.

![Hình 5. Bên trái mỗi cặp: 4 tấm ván và 12 tấm ván dọc đường cong y = x². Bên phải: cũng những tấm ấy đẩy vào một cột, cao 1, rộng 1/4 hoặc 1/12.](figs/05-vi.svg)

| Tập hợp trên sàn | Phủ bằng gì | Tổng diện tích |
|---|---|---|
| một điểm | một hình vuông cạnh $s$ | $s^2$ |
| một đoạn thẳng dài $1$ mét | một tấm ván rộng $s$ | $s$ |
| mép căn phòng tròn | các ô ở mép | nhỏ hơn $\frac8k$ |
| đường cong $y=x^2$ đến $x=1$ | $n$ tấm ván | $\frac1n$ |

Cách đặt ván dùng được cho đường cong của mọi hàm liên tục trên một đoạn, kể cả khi đường cong lên rồi lại xuống. Mỗi tấm ván là phần nằm giữa chỗ thấp nhất và chỗ cao nhất trong một dải, tức là đúng phần nằm giữa hai cái nắp. Lời hứa của Alice ở căn phòng xanh nói rằng tổng các phần ấy nhỏ bao nhiêu tùy ý. Cũng vậy, mặt trên của một đống tuyết không nhảy bậc có thể tích bằng 0 trong không gian. Nó chỉ là lớp da của tuyết.

Giờ ta nói được những bậc nhảy nào là vô hại. **Chỗ nhảy bậc** là chỗ mà tại đó chiều cao không liên tục: gần đó bao nhiêu tùy ý vẫn có những chiều cao chênh với chiều cao tại chỗ ấy một mức cố định, như mức $1$ mét ở chân tường. Cho một chiều cao trên một hình hộp đóng, bị chặn bởi số $M$, nghĩa là luôn nằm giữa $-M$ và $M$, và mọi chỗ nhảy bậc nằm trong một tập có thể tích bằng 0. Ta phủ các chỗ ấy bằng hữu hạn cái hộp có tổng dưới $\varepsilon$. Trên các hộp này, hai cái nắp cách nhau không quá $2M$, nên chúng chỉ góp vào khe hở chưa tới $2M\varepsilon$.

Ta nới mỗi hộp rộng thêm một chút, ít đến mức tổng vẫn dưới $\varepsilon$. Khi ấy không có chỗ nhảy bậc nào nằm đúng trên mép của phần đã phủ. Phần sàn còn lại, lấy cả mép, không có chỗ nhảy bậc nào, nên ở đó lời hứa của căn phòng xanh vẫn đúng. **Nếu chiều cao bị chặn, và các chỗ nhảy bậc làm thành một tập có thể tích bằng 0, thì chiều cao ấy khả tích.**

Nhờ vậy ta có tích phân trên một cái sàn $D$ với hình dạng gần như tùy ý: vẽ một hình hộp quanh $D$, và cho chiều cao bằng $0$ ở những chỗ ngoài $D$. Hộp lớn hơn cũng chỉ thêm vào những số 0. Có hai điều kiện. Thứ nhất, thể tích của mép sàn $D$ phải bằng 0, khi ấy ta nói $D$ **đo được theo Jordan**. Thứ hai, chiều cao trên $D$ phải bị chặn, và các chỗ nhảy bậc bên trong $D$ cũng phải làm thành một tập có thể tích bằng 0. Nếu cắt sàn theo một đường có thể tích bằng 0, thì thể tích trên hai phần cộng lại bằng thể tích cả đống.

## Đám bụi

"Thế thì cái gì mỏng cũng vô hại," Oliver nói, rồi cậu đi tìm thứ gì còn mỏng hơn một đường kẻ. Cậu tìm thấy bụi. Trên một cái sàn một mét nhân một mét, cho tuyết cao $1$ mét ở mỗi chỗ mà cả hai tọa độ đều là phân số, chẳng hạn $(\frac12;\ \frac37)$, còn mọi chỗ khác để trống. Giữa hai phân số bất kỳ còn có những phân số khác, và có cả những số không viết được thành phân số, như $\frac{\sqrt2}2$. Vì thế ô *nào* cũng vừa có bụi vừa có chỗ trống, dù ô nhỏ đến đâu.

![Hình 6. Bụi của các phân số, với mẫu số đến 5, đến 10 và đến 20. Các dải trắng cạnh những phân số đơn giản về sau cũng đầy lên: khi lấy mọi mẫu số, ô nào cũng có bụi.](figs/06-vi.svg)

Ô nào cũng có chiều cao nhỏ nhất là $0$ và chiều cao lớn nhất là $1$. Trên mọi tấm lưới, tổng dưới là $0$, tổng trên là $1$, và ông bán sữa có tìm đến mùa hè cũng không ra giá. Không thể nói thể tích của đống tuyết này là bao nhiêu. Thể tích của chính đám bụi cũng không bằng 0. Giả sử hữu hạn cái hộp, hộp nào cũng có đủ mép, phủ kín đám bụi. Nếu chúng bỏ sót một chỗ trên sàn, thì chúng bỏ sót cả một hình vuông nhỏ quanh chỗ ấy, mà trong hình vuông đó lại có bụi. Vậy chúng không bỏ sót chỗ nào. Chúng phủ kín cả sàn, nên tổng diện tích ít nhất là $1$, không thể nhỏ hơn một số $\varepsilon$ bé.

Nhưng nếu ta được dùng *vô số* cái hộp thì sao? Ta có thể viết các hạt bụi thành một danh sách, trước hết là những chỗ có mẫu số nhỏ, rồi đến mẫu số lớn hơn. Đặt lên hạt đầu tiên một tấm ván có diện tích $\frac\varepsilon2$, lên hạt tiếp theo một tấm $\frac\varepsilon4$, lên hạt sau đó một tấm $\frac\varepsilon8$, và cứ thế. Hạt nào cũng có ván, và tất cả ván cộng lại không quá $\varepsilon$.

![Hình 7. Ván cho một danh sách không có điểm cuối. Mỗi tấm có diện tích bằng nửa tấm trước, và tất cả nằm gọn trong một dải có diện tích ε.](figs/07-vi.svg)

Một tập phủ được như vậy gọi là **có độ đo 0**. Henri Lebesgue đã chứng minh rằng một chiều cao bị chặn khả tích khi và chỉ khi các chỗ nhảy bậc có độ đo 0. Chứng minh ấy thuộc về một cuốn sau của bộ sách, còn ở đây ta tạm tin. Đống bụi không hề trái với điều này, vì chiều cao ở đó nhảy bậc tại *mọi* chỗ trên sàn: sát mỗi chỗ trống đều có bụi, và sát mỗi hạt bụi đều có chỗ trống.

## Con đường đã đi

![Hình 8. Con đường từ căn phòng tròn đến quy tắc về các bậc nhảy.](figs/08-vi.svg)

Ông bán sữa trả đủ $314$ ly. Giờ thì phòng nào trong kho ông cũng tính được thể tích, vậy mà ông vẫn chưa vui, vì phải có người ngồi cộng các hộp. Với $128$ dải trên mỗi mét, riêng một căn phòng nhỏ đã có hơn năm mươi nghìn hộp. Trên bức tường sau lưng ông treo một con dao dài bằng cánh cửa, hai đầu đều có tay cầm, như thể làm ra cho hai người dùng. Thay vì xếp hộp, liệu có thể cắt tuyết ra không?

## Bí mật toán học

> **Tập có thể tích bằng 0:** tập $Z$ có thể tích bằng 0 nếu với mỗi $\varepsilon>0$ có *hữu hạn* hình hộp $B_1,\dots,B_k$ phủ kín $Z$, với
>
> $$v(B_1)+\cdots+v(B_k)<\varepsilon$$
>
> Đồ thị của một hàm liên tục trên một hình hộp đóng có thể tích bằng 0.
>
> **Bậc nhảy vô hại:** cho $f$ là một hàm bị chặn trên hình hộp đóng $Q$. Nếu các điểm mà tại đó $f$ không liên tục làm thành một tập có thể tích bằng 0, thì $f$ khả tích trên $Q$.
>
> **Tích phân trên một miền:** cho miền $D$ nằm trong hình hộp $Q$, và biên của $D$ có thể tích bằng 0. Cho $f$ bị chặn trên $D$, và liên tục trên $D$, chỉ trừ một tập có thể tích bằng 0. Gọi $f_D$ là hàm bằng $f$ trên $D$ và bằng $0$ bên ngoài. Khi đó $f_D$ khả tích trên $Q$, và ta viết
>
> $$\iint_Df\,dA=\iint_Qf_D\,dA,\qquad v(D)=\iint_D1\,dA$$
>
> Nếu phần chung của hai miền như thế, $D_1$ và $D_2$, có thể tích bằng 0, thì tích phân của $f$ trên cả hai miền gộp lại bằng tổng hai tích phân.

Cách đọc các ký hiệu: $v(B)$ là diện tích của $B$ nếu ở trên sàn, và là thể tích của $B$ nếu ở trong không gian. Chữ $D$ dưới dấu tích phân cho biết đống tuyết đứng trên sàn nào. Biên của $D$, tức là cái mép trong truyện, gồm những điểm mà gần đó bao nhiêu tùy ý vẫn có cả điểm thuộc $D$ lẫn điểm ngoài $D$. Ở $v(D)$, đống tuyết cao $1$, nên thể tích có cùng con số với diện tích sàn. Trong truyện, $v(D)=\pi$ với căn phòng tròn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cho bằng $0$ ở bên ngoài | Hình vuông quanh căn phòng tròn | Kẻ được lưới cho sàn có hình bất kỳ |
| Ô ở mép | Khe hở vẫn cao, nhưng sàn bên dưới hẹp dần | Thấy vì sao bậc nhảy vô hại |
| Có thể tích bằng 0 | Hữu hạn tấm ván, gộp lại nhỏ hơn mọi cái cốc | Biết được bỏ qua đường nào |
| Đường cong không nhảy bậc | Các tấm ván đẩy vào một cột | Xét một cái mép mà không phải đếm ô |
| Đám bụi | Ô nào cũng có tuyết và có chỗ trống | Nhớ rằng có những đống tuyết không tính được thể tích |
| Có độ đo 0 | Ván $\frac\varepsilon2$, $\frac\varepsilon4$, $\frac\varepsilon8$, ... | Hiểu tiêu chuẩn của Lebesgue |

## Thử nghĩ xem

1. Vì sao thể tích của biên một tam giác bằng 0, dù hai cạnh của nó có thể nằm chéo so với lưới?
2. Oliver đổi chiều cao của tuyết tại một triệu điểm, mỗi điểm đổi chưa tới $10$ mét. Vì sao ông bán sữa không phải sửa hóa đơn?
3. Nếu tuyết cao $1$ mét tại các điểm $(\frac12;\ 0)$, $(\frac13;\ 0)$, $(\frac14;\ 0)$, ... không có điểm cuối, và cao $0$ ở mọi chỗ khác thì sao? Đống tuyết ấy có tính được thể tích hay không?

::: {.answers}
**Lời giải.** 1. Mỗi cạnh là một đoạn thẳng. Cạnh ấy là đồ thị của một hàm liên tục, hoặc nằm dọc, và khi đó một tấm ván mỏng là đủ phủ. Ba tập có thể tích bằng 0 gộp lại vẫn có thể tích bằng 0: phủ mỗi tập bằng những tấm ván có tổng dưới $\frac\varepsilon3$. 2. Một triệu điểm phủ được bằng một triệu hình vuông nhỏ bao nhiêu tùy ý, nên chúng có thể tích bằng 0. Chiều cao bị chặn trên một tập như vậy không được tính đến. 3. Tính được, và thể tích ấy bằng $0$. Tất cả các điểm này nằm trên một cạnh của sàn, tức là trên một đoạn thẳng, và một tấm ván mỏng phủ được cả. Vậy là có vô số bậc nhảy mà chúng vẫn có thể tích bằng 0.
:::

## Ghi chú lịch sử

**Hàm số làm tích phân mất nghĩa.** Năm 1829, Peter Gustav Lejeune Dirichlet đăng trên tạp chí của Crelle một bài về các chuỗi sin và cosin. Ở những trang cuối, ông hỏi: những hàm nào thì mới có tích phân? Để nhắc người đọc cẩn thận, ông đưa ra một ví dụ: cho hàm nhận một giá trị cố định khi $x$ là phân số, và một giá trị cố định khác khi $x$ không phải là phân số. Tại mỗi chỗ, hàm đều có giá trị rõ ràng, vậy mà theo lời ông, các tích phân của hàm ấy sẽ mất hết ý nghĩa. Đống bụi của Oliver chính là hàm này, với hai hướng thay cho một.

*Nguồn: P. G. Lejeune Dirichlet, "Sur la convergence des séries trigonométriques", 1829, arXiv 0806.1294.*

**Những căn nhà chứa tuyết.** Trên vùng núi Mallorca có những căn nhà xây ra để chứa tuyết. Người ta đào một cái hố, có nơi hình bầu dục, có nơi hình chữ nhật, lát đá dưới đáy rồi xếp tường đá khô quanh hố. Tường nhô lên khỏi mặt đất chừng một mét rưỡi và đỡ một mái ngói hoặc mái lau. Bên hông có những ô cửa để đổ tuyết vào. Mỗi khi tuyết rơi, những người thợ tuyết phải gom thật nhanh, vì tuyết rất được giá. Vậy là có những người thợ nề đã cho kho tuyết một cái mép cong.

*Nguồn: Consell de Mallorca, Serra de Tramuntana, "Snow houses".*
