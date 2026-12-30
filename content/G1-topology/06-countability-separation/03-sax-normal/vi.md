---
title: Thợ rèn và nhà thiên văn
form: 2
quote: "Chúng tôi với cánh thợ rèn chẳng có điểm nào chung. Xin ông rào kỹ chỗ ấy lại."
by: "Các nhà thiên văn, đơn gửi trưởng bưu điện"
---

Sáu giờ sáng, các ông thợ rèn ở Topolia bắt đầu nện búa. Cũng đúng sáu giờ sáng, các nhà thiên văn bắt đầu đi ngủ. Mọi rắc rối chỉ có thế.

Hai bên đã thư qua thư lại nhiều năm. Viên gạch bay qua cửa sổ bưu điện chẳng qua là bức thư mới nhất, gửi mà quên dán tem.

::: {.verse}
**Thư qua thư lại**

| Kính thưa các bác thợ rèn,
| Chúng tôi thức trắng, tắt đèn, soi sao.
| Sáu giờ chợp mắt được nào,
| Búa đâu chan chát nện vào bên tai.
|
| Kính thưa các vị thức dai,
| Chúng tôi vừa ngủ, ngỡ ai kéo đàn:
| Ống dòm cọt kẹt trên giàn,
| Quay sang phía Bắc lại ran một hồi.
|
| Thôi thì mỗi phía một nơi,
| Trồng cho hàng giậu kín trời hai bên.
:::

Hội đồng giao ông Edmund dựng hàng rào, vì cửa sổ vỡ là cửa sổ của ông. Cô bé Alice, cậu bạn Oliver và giáo sư Abel đi cùng, phần để giúp một tay, phần để xem ông tính làm gì với viên gạch.

Hàng rào ấy là gì thì ở truyện trước hội đồng đã ghi rõ. Mỗi nhóm được một khu phố mở. (Trên bản đồ, trên phố hay trên mặt đồng hồ, khu mở là khu mà ai ở trong đó cũng nhích được một chút về mọi phía mà chưa ra khỏi khu.) Khu thứ nhất chứa trọn các ông thợ rèn, khu thứ hai chứa trọn các nhà thiên văn, và hai khu không gặp nhau. Một không gian là **chuẩn tắc** nếu nó là $T_1$, tức mỗi điểm là một tập đóng, và nếu cứ hai tập đóng không có điểm chung là dựng được một hàng rào như thế. Câu hỏi là ở những nơi nào ta chắc chắn làm được.

## Vì sao chỉ nhóm đóng mới được nộp đơn

Oliver hỏi sao cứ phải là nhóm đóng. Hai nhóm không có người nào chung thì đóng hay không cũng tách ra được chứ?

Thử nhìn đồng hồ thay vì nhìn bản đồ. Đêm thuộc về các nhà thiên văn, kéo dài cho đến sáu giờ nhưng không tính đúng lúc sáu giờ. Ngày thuộc về các ông thợ rèn, bắt đầu từ sáu giờ và tính cả lúc ấy. Hai bên không có thời điểm nào chung. Thế nhưng khu mở nào chứa các ông thợ rèn cũng phải chừa cho lúc sáu giờ một khoảng trống ở cả hai phía, mà ngay trước sáu giờ thì bao giờ cũng còn một chút đêm.

![Hình 1. Đêm hết trước 6 giờ, ngày bắt đầu đúng lúc 6 giờ. Khu mở nào chứa trọn ngày cũng lấn sang đêm một đoạn. Nét đứt là mở, nét liền là đóng.](figs/01-vi.svg)

Đêm không phải là tập đóng, vì lúc sáu giờ thuộc bao đóng của đêm mà không thuộc đêm. Một nhóm đã áp sát một điểm của nhà bên đến mức ấy thì không hàng rào nào tách nổi. Nhóm không đóng thì có thể gặp chuyện đó. Còn khi cả hai nhóm đều đóng thì không: mỗi ông thợ rèn có một khu mở không vướng nhà thiên văn nào, và mỗi nhà thiên văn có một khu mở không vướng ông thợ rèn nào. Vậy ai cũng có hàng giậu riêng quanh nhà mình. Việc còn lại là từ bao nhiêu hàng giậu ấy làm nên một hàng rào chung cho cả nhóm.

## Hàng rào rộng đều

Các ông thợ rèn sống dọc một con đường thẳng, bắt đầu từ cây cầu rồi chạy mãi về phía Đông. Các nhà thiên văn sống dọc một con kênh. Ở chỗ cây cầu, kênh nằm cách đường $1$ dặm về phía Bắc, rồi cứ uốn lại gần đường mà không bao giờ chạm tới: đi được $x$ dặm thì khoảng cách từ đường sang kênh là $\frac1x$ dặm. Viết bằng số, con đường là $y=0$, con kênh là $y=\frac1x$, cả hai lấy với $x\ge1$. Cả hai đều đóng và không có điểm chung.

Trong túi Oliver có một cây thước. Ở Topolia không ai dùng thước, nhưng cây thước này mang từ nhà sang, và cậu muốn dùng nó cho ra việc. Cậu đề nghị làm dọc đường và dọc kênh hai dải đất rộng bằng nhau, và đã sẵn sàng đóng chiếc cọc đầu tiên.

| Đi được bao nhiêu dặm | 1 | 10 | 100 | 1000 |
|---|---:|---:|---:|---:|
| Từ đường sang kênh | 1 | 0,1 | 0,01 | 0,001 |
| Đủ chỗ cho hai dải rộng 0,04 không? | đủ | đủ | không | không |

Mỗi dải rộng $0{,}04$ dặm thì hai dải cần $0{,}08$ dặm, nên từ sau dặm $12{,}5$ chúng chồng lên nhau. Làm dải hẹp hơn thì chỗ hỏng chỉ lùi xa hơn về phía Đông. Khoảng cách giữa hai tập này bằng $0$: muốn gần bao nhiêu cũng tìm được một ông thợ rèn và một nhà thiên văn ở gần nhau đến thế, vậy mà không ông thợ rèn nào là nhà thiên văn. "Đóng và không có điểm chung" không có nghĩa là "cách nhau một quãng".

![Hình 2. Con đường, con kênh và hai dải cùng rộng 0,04 dặm. Từ sau dặm 12,5, hai dải chồng lên nhau. Hình bắt đầu từ dặm 5, và chiều cao được vẽ phóng to hơn chiều dài rất nhiều.](figs/02-vi.svg)

"Vậy đừng đo hàng rào nữa," Alice nói. "Hãy đo từng ngôi nhà."

Ý cô là thế này. Lấy một ngôi nhà $z$ bất kỳ. Gọi $d(z,F)$ là khoảng cách từ nhà đến con đường $F$, và $d(z,G)$ là khoảng cách từ nhà đến con kênh $G$. Nhà nào gần đường hơn thì về phía thợ rèn. Nhà nào gần kênh hơn thì về phía các nhà thiên văn. Chẳng hạn ở dặm thứ $10$, ngôi nhà nằm cách đường $0{,}02$ dặm về phía Bắc thì cách kênh chừng $0{,}08$ dặm, nên thuộc về thợ rèn. Ngôi nhà cách đường $0{,}07$ dặm thì chỉ cách kênh chừng $0{,}03$ dặm, nên thuộc về các nhà thiên văn.

$$U=\{z : d(z,F)<d(z,G)\},\qquad V=\{z : d(z,G)<d(z,F)\}$$

Không nhà nào thuộc cả hai phía, vì không số nào vừa nhỏ hơn vừa lớn hơn một số khác. Ông thợ rèn nào cũng ở trong $U$: ông cách đường một khoảng bằng $0$, còn cách kênh một khoảng lớn hơn $0$, vì kênh là tập đóng nên quanh ông có một khoảng trống không có nhà thiên văn nào. Và $U$ là tập mở. Dời ngôi nhà đi một chút thì mỗi khoảng cách thay đổi không quá quãng vừa dời, nên nhà đang gần đường hơn, dời đủ ít, vẫn gần đường hơn.

![Hình 3. Mỗi nhà về phía gần nó hơn. Đường ranh giới mỗi lúc một sát cả đường lẫn kênh mà không chạm bên nào. Những nhà nằm đúng trên ranh giới không thuộc về ai.](figs/03-vi.svg)

Đất cho phép rộng đến đâu thì hàng rào rộng đến đó, chẳng ai phải nói trước con số nào. Vậy không gian nào có các tập mở sinh ra từ một khoảng cách thì cũng chuẩn tắc. Ông Edmund ghi lại, rồi hỏi ở những thành phố không có thước thì làm sao. Những nơi như thế ông có nhiều lắm.

## Hai nếp gập của ông Bernard

Về chuyện này đã có thư của ông thủ thư Bernard. Ông trông coi những thành phố compact: hễ một họ khu phố mở phủ kín thành phố thì chỉ hữu hạn khu trong đó đã đủ phủ kín. Nếu thành phố lại là Hausdorff, tức hai điểm khác nhau nào cũng có hai khu không gặp nhau, thì ông không cần thước. Ông gập bài toán lại hai lượt.

Lần đầu, lấy một nhà thiên văn $y$ đối diện với tất cả các ông thợ rèn. Với mỗi ông thợ rèn $x$ có hai khu không gặp nhau: $U_x$ quanh ông và $V_x$ quanh $y$. Hữu hạn khu $U_x$ có phủ hết các ông thợ rèn không? Compact chỉ nói về cả thành phố. Vậy hãy thêm một khu nữa: tất cả những ai không phải thợ rèn. Khu này mở, vì nhóm thợ rèn là tập đóng. Bây giờ cả thành phố đã được phủ kín, nên hữu hạn khu là đủ, và khu vừa thêm thì bỏ đi được, vì trong đó không có ông thợ rèn nào. Gộp mấy khu $U_x$ còn lại. Ở phía bên kia, chỉ giữ phần chung của những khu $V_x$ đi kèm. Phần chung này chứa $y$ và không gặp khu nào trong mấy khu vừa gộp.

![Hình 4. Nếp gập thứ nhất. Ba khu phủ hết các ông thợ rèn, còn nhà thiên văn y giữ phần chung của ba khu đi kèm.](figs/04-vi.svg)

Bây giờ mỗi nhà thiên văn đều có một khu riêng, rào khỏi toàn bộ thợ rèn. Nếp gập thứ hai làm y như thế, chỉ đổi vai. Hữu hạn khu riêng ấy phủ hết các nhà thiên văn, và ông gộp các khu ấy lại làm phía thiên văn của hàng rào. Khu nào trong số đó cũng đi kèm một khu chứa trọn các ông thợ rèn. Phần chung của những khu đi kèm là phía thợ rèn.

Hữu hạn: tất cả trông vào hai chữ ấy. Phần chung của ba khu mở là khu mở. Phần chung của vô hạn khu mở thì chưa chắc. Các khoảng $(-\frac1n;\ \frac1n)$ với $n=1,2,3$ và cứ thế chỉ có chung một điểm $0$, mà một điểm trên phố Dài thì chẳng có khoảng trống nào. Vậy compact cộng với Hausdorff cho ta chuẩn tắc. Riêng một trong hai thì không đủ. Vùng ngoại ô ở truyện trước là compact, mà hai khu không rỗng nào cũng gặp nhau. Con phố có cây kèn là Hausdorff, mà còn chưa chính quy.

## Hai ông đốc công thay phiên nhau

Nhiều thành phố không compact. Nhưng có nơi còn giữ được tính chất khiêm tốn hơn của những ngọn đèn: từ phủ mở nào cũng chọn ra được một danh sách đếm được mà vẫn phủ kín. Nơi như thế gọi là Lindelöf. Giả sử thành phố còn chính quy, nhờ đó mỗi ông thợ rèn có một khu mà bao đóng không chạm nhà thiên văn nào, và mỗi nhà thiên văn có một khu mà bao đóng không chạm ông thợ rèn nào. Khi ấy, vẫn nhờ thêm một khu như lúc nãy, phía thợ rèn có một danh sách khu $U_1,U_2,U_3,\ldots$ phủ hết các ông, phía thiên văn có danh sách $V_1,V_2,V_3,\ldots$ Hai danh sách chồng lên nhau ở nhiều chỗ, và dài quá, không gập theo kiểu ông Bernard được.

Người ta bèn giao hai danh sách cho hai ông đốc công, mỗi ông một cây kéo tỉa cây, và bắt họ thay phiên nhau. Ở lượt $n$, ông đốc công bên thợ rèn trồng giậu quanh $U_n$, sau khi đã cắt bỏ bao đóng của $V_1$ đến $V_n$. Rồi ông đốc công bên thiên văn trồng giậu quanh $V_n$, sau khi đã cắt bỏ bao đóng của $U_1$ đến $U_n$.

![Hình 5. Hai lượt trên một con phố. Ở trên là các khu trước khi cắt, còn chồng lên nhau. Ở dưới là phần còn lại sau khi cắt. Nhóm nào vẫn được phủ hết nhóm ấy, và không còn chỗ nào chồng lên nhau.](figs/05-vi.svg)

Có ai mất chỗ không? Không, vì người ta chỉ cắt bao đóng của các khu bên kia, mà những bao đóng ấy chưa bao giờ chạm tới ai bên này. Mảnh bên này có gặp mảnh bên kia không? Trong hai mảnh, có một mảnh được trồng giậu sau, và trước đó nó đã bị cắt sạch phần thuộc mảnh kia. Vậy chẳng mảnh nào gặp mảnh nào.

Nhưng sao phải thay phiên? Ông đốc công bên thợ rèn muốn cắt luôn mọi $V_n$ ngay buổi sáng đầu tiên rồi về nhà. Không được. Phần ông cắt bỏ phải là tập đóng, nếu không thì khu của chính ông có thể không còn mở nữa, mà gộp vô hạn tập đóng lại thì chưa chắc được tập đóng. Các đoạn đóng $[\frac12;\ 1],\ [\frac13;\ 1],\ [\frac14;\ 1]$ và cứ thế gộp lại thành $(0;\ 1]$. Cắt phần ấy khỏi $(-1;\ 1)$ thì phần còn lại dừng ở nhà $0$, và nhà này mất hết khoảng trống bên phải.

Vậy không gian chính quy và Lindelöf nào cũng chuẩn tắc. Các khung giờ $[a,b)$ trên chiếc đồng hồ bưu điện là một ví dụ. Không cây thước nào hợp với chúng, nhưng chúng là Lindelöf. Chúng cũng chính quy, vì phần ở ngoài một khung giờ lại là hợp của những khung giờ: mỗi khung vừa mở vừa đóng, một hàng giậu trùng với bao đóng của chính mình.

## Hàng người trước quầy

Khi mọi người trở về, trước quầy của ông Edmund có một hàng người, mà là loại hàng rất dài. Hàng này **sắp thứ tự tốt**: chọn từ đó ra một nhóm bất kỳ, nhóm ấy luôn có người đứng đầu. Hàng đông đến mức không danh sách nào ghi hết (ta tạm tin là có những hàng như thế), không cây thước nào hợp với nó, nó không compact mà cũng không Lindelöf.

Trong hàng người, thế nào là khu mở? Riêng một mình người số $5$ đã là một khu mở, vì người số $4$ đứng ngay trước, người số $6$ đứng ngay sau, ở giữa không còn ai. Nhưng sau tất cả các số $1,2,3,\ldots$ có một người, ta gọi là $\omega$, mà ngay trước mặt không có ai đứng sát: giữa ông và số nào cũng còn vô số người khác. Khu mở nào có $\omega$ cũng phải có mọi người kể từ một số nào đó trở đi. Vậy luật là: khu mở đã có ai thì phải có cả một đoạn hàng dừng lại ở người ấy. Nếu có người đứng sát ngay trước, hoặc nếu đó là người đầu hàng, thì đoạn ấy có thể chỉ gồm một mình người ấy. Phía sau lưng thì khỏi lo, vì sau ai cũng có người kế tiếp.

Trong hàng có cả thợ rèn lẫn nhà thiên văn, và nhóm nào cũng đóng. Ông Edmund có phải gọi hai ông đốc công không? Alice chỉ nhờ từng người nhìn về phía quầy. Vì nhóm thiên văn là tập đóng, mỗi ông thợ rèn có một đoạn hàng dừng lại ở ông mà không có nhà thiên văn nào. Ông trải áo khoác ra giữ chỗ cả đoạn ấy. Mỗi nhà thiên văn cũng giữ một đoạn không có ông thợ rèn nào.

![Hình 6. Hàng người, quầy ở bên trái. Mỗi người giữ một đoạn dừng lại ở mình và không có ai của nhóm kia. Nhà thiên văn ω không có ai đứng sát ngay trước, nên đoạn của ông có vô số chỗ.](figs/06-vi.svg)

Có khi nào một ông thợ rèn và một nhà thiên văn cùng giữ một chỗ không? Giả sử có, và ông thợ rèn đứng gần quầy hơn. Đoạn của nhà thiên văn chạy liền một mạch từ chỗ nhà thiên văn đến một chỗ không nằm sau ông thợ rèn. Vậy đoạn ấy chạy qua chính ông thợ rèn. Nhưng nó đã được chọn sao cho không có thợ rèn nào. Chứng minh ngắn nhất trong ngày: ai nấy cùng nhìn về một phía.

## Con đường đã đi

Bốn loại thành phố bây giờ chắc chắn có hàng rào, mỗi loại vì một lý do riêng.

![Hình 7. Bốn lối lên bậc cao nhất của chiếc thang, và thứ làm nên việc ở mỗi lối.](figs/07-vi.svg)

| Thành phố | Hàng rào nhờ đâu mà có | Có thể hỏng ở chỗ nào |
|---|---|---|
| Có thước đo | Mỗi nhà về phía gần hơn | Nếu một nhóm không đóng, có thể có người bên kia cách nhóm ấy một khoảng bằng $0$ |
| Compact và Hausdorff | Gập hai lượt, mỗi lượt dùng hữu hạn khu | Phần chung của vô hạn khu mở chưa chắc là mở |
| Chính quy và Lindelöf | Hai đốc công thay phiên nhau | Cắt một lần cho xong thì khu còn lại có thể mất khoảng trống |
| Hàng người sắp thứ tự tốt | Ai cũng nhìn về phía quầy | Ở loại hàng khác, một đoạn phía trước có khi chưa đủ làm khoảng trống |

::: {.verse}
**Hàng rào**

| Đừng đo hàng rào nữa,
| Hỏi nhà gần bên nào.
| Nhà nào còn lưỡng lự
| Làm ranh giới, không sao.
|
| Không có thước thì gập,
| Gập một rồi gập hai.
| Danh sách dài thì tỉa
| Thay phiên, chớ có sai.
|
| Xếp hàng thì cứ ngó
| Về phía quầy là xong.
| Edmund đếm: "Ba cách."
| Alice: "Bốn chứ, ông!"
:::

Hàng rào giữa con đường và con kênh đến nay vẫn đang dựng, vì nó không có đầu phía Đông. Ông Edmund giữ viên gạch lại để chặn thư. Tối hôm ấy, dưới viên gạch có một lá thư ghi đúng phố, đúng số nhà, mà cả nhà đó chưa ai nghe nói đến người nhận. Lá thư đến sớm bốn mươi năm. Một địa chỉ nói được cả *ở đâu* lẫn *khi nào* thì viết ra sao?

## Bí mật toán học

> Một không gian là **chuẩn tắc** nếu nó là $T_1$ và hai tập đóng $F,G$ bất kỳ với $F\cap G=\varnothing$ nằm trong hai tập mở $U\supseteq F$ và $V\supseteq G$ với $U\cap V=\varnothing$.
>
> **Định lý.** Mỗi không gian sau đây là chuẩn tắc:
>
> 1. không gian compact Hausdorff,
>
> 2. không gian chính quy Lindelöf, do đó cả không gian chính quy có cơ sở đếm được,
>
> 3. không gian metric, với $U=\{z:d(z,F)<d(z,G)\}$ và $V=\{z:d(z,G)<d(z,F)\}$,
>
> 4. tập sắp thứ tự tốt với tô pô thứ tự của nó, tức là với các tập mở như trong hàng người.
>
> Với các danh sách ở mục 2, người ta lấy
>
> $$U_n'=U_n\setminus(\overline{V_1}\cup\cdots\cup\overline{V_n}),\qquad V_n'=V_n\setminus(\overline{U_1}\cup\cdots\cup\overline{U_n}).$$

Cách đọc các ký hiệu: $F\cap G$ là phần chung của $F$ và $G$, $\varnothing$ là tập rỗng. $A\setminus B$ là phần còn lại của $A$ sau khi cắt bỏ $B$. Dấu $\cup$ gộp các tập lại. Dấu gạch ngang phía trên là bao đóng. $d(z,F)$ là số lớn nhất không vượt quá khoảng cách nào từ $z$ đến một điểm của $F$. Công thức ở mục 3 dành cho hai tập không rỗng. Nếu một tập rỗng thì lấy tập rỗng và cả không gian làm hai khu.

Bốn loại này khác nhau. Các khung giờ không có thước và không compact, còn hàng người trước quầy không thuộc loại nào trong ba loại đầu.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cả hai tập đều phải đóng | Sáu giờ sáng | Biết hàng rào có thể hỏng vì đâu |
| Khoảng cách bằng $0$ mà không có điểm chung | Con đường và con kênh | Không tin vào hàng rào rộng đều |
| Metric thì chuẩn tắc | Mỗi nhà về phía gần hơn | Dựng cả hai khu bằng một quy tắc |
| Compact Hausdorff thì chuẩn tắc | Ông Bernard gập hai lượt | Đi từ từng điểm đến cả một tập |
| Chính quy Lindelöf thì chuẩn tắc | Hai đốc công với cây kéo | Thay "hữu hạn" bằng "lần lượt từng cái" |
| Sắp thứ tự tốt thì chuẩn tắc | Ai cũng nhìn về phía quầy | Có những không gian chuẩn tắc mà không thước nào hợp |

## Thử nghĩ xem

1. Trên phố Dài, cho $F$ là các nhà $2,3,4,\ldots$ và $G$ là các nhà $2+\frac12,\ 3+\frac13,\ 4+\frac14$ và cứ thế. Có hàng rào rộng đều không? Có hàng rào không?
2. Trong nếp gập đầu, sao ông Bernard không gộp luôn tất cả các khu $U_x$, mỗi ông thợ rèn một khu, rồi giữ phần chung của tất cả các khu $V_x$?
3. Ông đốc công bên thợ rèn vội, nên ở lượt $n$ chỉ cắt bao đóng của $V_1$ đến $V_{n-1}$. Ông kia vẫn làm như cũ. Bây giờ các mảnh có gặp nhau không?

::: {.answers}
**Lời giải.** 1. Nhà $n$ và nhà $n+\frac1n$ chỉ cách nhau $\frac1n$, nên không bề rộng nào đủ hẹp cho tất cả. Nhưng hai nhóm đều đóng và không có nhà chung, nên mỗi nhà trên phố cứ về phía gần hơn, và thế là có hàng rào. 2. Từng khu $V_x$ thì mở, nhưng phần chung của vô hạn khu mở có thể không còn khoảng trống nào quanh $y$. Trong thành phố compact, ông chỉ cần hữu hạn khu. 3. Không. Lấy mảnh thứ $n$ của ông và mảnh thứ $m$ của ông kia. Nếu $m<n$ thì chính ông đã cắt $V_m$. Nếu $m\ge n$ thì ông kia đã cắt bao đóng của $U_n$. Khi $m=n$ phải có người cắt, và một trong hai ông cắt là đủ.
:::

## Ghi chú lịch sử

**Tô pô trong trại tù binh.** Leopold Vietoris bị thương nặng ngoài mặt trận năm 1914. Sau đó ông làm người dẫn đường trên núi cho quân đội Áo ở mặt trận Ý, và ở đó ông vẫn nghĩ về hình học. Năm 1918 ông có ba tháng ở Vienna và đọc cuốn sách của Hausdorff về tập hợp và không gian. Tháng 11 ông bị bắt, và trong chín tháng làm tù binh ông viết xong luận án tiến sĩ. Luận án được in năm 1921. Trong các công trình những năm ấy, ông đưa ra khái niệm không gian chính quy, là một trong những người đầu tiên định nghĩa không gian compact, và chứng minh rằng chúng chuẩn tắc, nói theo cách ngày nay. Ông mất năm 2002, vài tuần trước sinh nhật thứ 111. Bài toán mà ông Bernard gập hai lượt trong truyện này chính là định lý của Vietoris.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Leopold Vietoris", MacTutor History of Mathematics.*
