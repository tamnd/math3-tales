---
title: Tính bước, không tính phút
form: 2
quote: "Thuyền của bạn nằm ở trang cuối cùng mà bạn giở. Bao giờ cũng thế, vì thấy rồi thì còn ai giở nữa."
by: "Nội quy dán trên tường văn phòng bến cảng"
---

Bác hoa tiêu ở bến cảng không có tên. Bác chưa bao giờ thấy thiếu, vì hễ trên bến có ai gọi "Hoa tiêu ơi!" thì chỉ có mình bác ngoảnh lại. Chiều nào bác cũng chèo chiếc thuyền con đi hết các bến đậu trong cảng, xem mọi thứ đã buộc chắc chưa, và phải về trước khi trời tối. Chiều nay bác chưa đi được. Trên bến có một ông khách sáng nay vừa mua thuyền 58. Ông muốn biết thuyền có tên trong sổ cảng hay không, mà ông thì chẳng vội gì.

Sổ cảng ghi 1000 chiếc thuyền. Mỗi chiếc có một số hiệu sơn ở mũi, và mỗi hàng trong sổ ghi một số hiệu. Thuyền nào vào cảng trước thì được ghi trước, nên thuyền 37 đứng trước thuyền 80, còn thuyền 80 lại đứng trước thuyền 14. Có nhiều số hiệu bị khuyết, vì thuyền có chiếc chìm, có chiếc về già mở quán ăn.

"Tìm thì mất bao lâu?" ông khách hỏi.

## Phút của ai?

Bác hoa tiêu đọc được bốn số hiệu trong một giây. Oliver thì lần ngón tay theo từng hàng, đọc to từng số, mỗi giây được một. Vậy là với một câu hỏi, ông khách có thể nhận hai câu trả lời, câu nào cũng thật thà.

| Người đọc | Số lần nhìn để đọc hết sổ | Thời gian |
|---|---:|---:|
| Bác hoa tiêu, mỗi giây bốn lần nhìn | 1000 | 250 giây, tức 4 phút 10 giây |
| Oliver, mỗi giây một lần nhìn | 1000 | 1000 giây, tức 16 phút 40 giây |

Số phút tùy vào người đọc, tùy cả cặp kính và ngọn đèn trên bàn. Con số ở cột giữa thuộc về chính cách tìm, và với ai cũng như nhau. Thế là Alice ghi lại số lần nhìn thay cho số phút. Cô quy ước: một lần nhìn là đọc một số hiệu rồi so với 58.

![Hình 1. Hai người đọc cùng một cuốn sổ. Một lần nhìn và một giây được vẽ dài bằng nhau. Số lần nhìn bằng nhau, số giây thì không.](figs/01-vi.svg)

Viết một cách làm ra thành một số hữu hạn lời chỉ dẫn, sao cho ai cũng làm theo được, ta có một **thuật toán**. Một **bước** là một việc nhỏ mà cùng một người làm thì lần nào cũng mất chừng ấy thời gian, chẳng hạn so hai số với nhau. Máy tính cũng có những bước của mình: cộng hai số, so hai số, đọc một ô trong bộ nhớ. Nếu mọi bước đều cùng một loại, như các lần nhìn ở đây, thì mỗi người chỉ cần một phép nhân là ra số phút của riêng mình.

## Ông khách kém may

Cách làm thật thà là đọc từ hàng đầu đến hàng cuối. Cách ấy cần bao nhiêu lần nhìn? Còn tùy vận may của ông khách. Nếu thuyền của ông nằm ở hàng 1 thì nhìn một lần là xong. Nếu nằm ở hàng 1000 thì phải nhìn 1000 lần. Còn nếu trong sổ không có thuyền ấy thì cũng mất 1000 lần nhìn, vì chưa đọc hàng cuối thì chưa ai dám bảo là không có.

![Hình 2. Cùng một cuốn sổ, ba kiểu may rủi. Những hàng màu xám là những hàng đã đọc.](figs/02-vi.svg)

Oliver đề nghị lấy trung bình. Giả sử thuyền có trong sổ, và nằm ở hàng nào cũng dễ như nhau. Hàng đầu và hàng cuối cộng lại mất $1+1000$ lần nhìn, hàng thứ hai và hàng áp chót mất $2+999$, cặp nào cũng mất $1001$. Vậy trung bình mỗi lần tìm mất $500{,}5$ lần nhìn.

Nhưng người đứng đợi trên bến đâu cần nghe chuyện của người khách trung bình. Ông cần một lời hứa. Vì thế người ta tính cho trường hợp xấu nhất. Số hàng trong sổ, ở đây là $n=1000$, gọi là **kích thước** của dữ liệu vào. **Thời gian chạy** của một thuật toán là số bước nhiều nhất mà thuật toán ấy cần khi dữ liệu vào có kích thước $n$, ký hiệu là $T(n)$. Với cách đọc từng hàng, $T(n)=n$ lần nhìn. Lời hứa ấy đúng cho mọi chiếc thuyền, dù có tên trong sổ hay không.

Có khi phải hai con số mới nói hết được độ lớn của dữ liệu. Trên vòng đi của mình, bác hoa tiêu dừng ở từng bến đậu và nhìn dọc theo mỗi lối nước bắt đầu từ bến ấy. Cảng có $n$ bến và $m$ lối nước thì bác dừng $n$ lần, nhưng nhìn tới $2m$ lần, vì lối nào bác cũng nhìn hai lần, mỗi đầu một lần. Nếu mỗi lần dừng mất năm bước và mỗi lần nhìn mất một bước thì cả vòng hết $5n+2m$ bước. Số ấy không bao giờ quá $5$ lần $n+m$.

![Hình 3. Một cảng nhỏ có 5 bến đậu và 6 lối nước. Mỗi vạch cam là một lần nhìn dọc theo một lối, cả thảy 12 lần.](figs/03-vi.svg)

## Cuốn sổ trong ngăn kéo dưới cùng

Trong ngăn kéo dưới cùng, Alice tìm được cuốn sổ thứ hai. Vẫn 1000 chiếc thuyền ấy, nhưng ngày trước đã có người chép lại theo thứ tự số hiệu, từ nhỏ đến lớn. Cô mở sổ ra ở đúng chính giữa.

Để ai cũng thấy mình làm gì, cô chép mười lăm số hiệu lên một băng giấy. Số ở giữa là 42. Số 58 lớn hơn 42, mà bên trái 42 chỉ toàn số nhỏ hơn. Vậy là cả phần bên trái, cùng với số 42, không cần xem nữa. Chú mèo Euclid vốn thích những chỗ không ai cần đến, bèn sang ngồi ngay lên đó.

![Hình 4. Tìm số 58 trên băng giấy đã xếp thứ tự. Những số màu xám không cần xem nữa, và Euclid ngồi lên vài số trong đó.](figs/04-vi.svg)

| Lần nhìn | Những số còn lại | Số ở giữa | Biết được gì |
|---|---|---:|---|
| 1 | 15 số, từ 3 đến 94 | 42 | nhỏ quá, sang phải |
| 2 | 7 số, từ 49 đến 94 | 66 | lớn quá, sang trái |
| 3 | 3 số, từ 49 đến 58 | 55 | nhỏ quá, sang phải |
| 4 | 1 số, là 58 | 58 | thấy rồi |

Cách này gọi là **tìm kiếm nhị phân**: nhìn vào giữa, bỏ đi một nửa, rồi làm y như thế với phần còn lại. Nếu ông khách hỏi thuyền 60 thì bốn lần nhìn vẫn như trên, chỉ khác là lần cuối thấy 58 nhỏ quá. Khi ấy chẳng còn số nào, và câu trả lời là trong sổ không có thuyền 60.

Oliver mê lắm. Cậu làm y như vậy với cuốn sổ thứ nhất, vì nó nằm sẵn trên cùng. Băng giấy của cậu cũng có 42 ở giữa, nên cậu giao phần bên trái cho mèo. Tiếp đến là 21, 55, rồi 30, và chẳng còn số nào nữa. Cậu bước ra, lễ phép thưa với ông khách rằng cảng này không có thuyền 58.

"Tôi đang đứng trên nó đây," ông khách nói.

![Hình 5. Băng giấy của Oliver, ghi theo thứ tự vào cảng. Mèo được phần bên trái, mà số 58 lại ở trong đó.](figs/05-vi.svg)

::: {.verse}
**Con mèo trên cuốn sổ**

| Nửa sổ nào khỏi tìm,
| Nửa ấy của chú mèo.
| Mỗi lần ta bỏ bớt,
| Mèo dậy, lại sang theo.
|
| Gặp cuốn sổ lộn xộn,
| Mèo ngồi, chớ vội tin:
| Con số ta đang hỏi
| Dưới bụng mèo nằm im.
:::

## Lời hứa của con mèo

Vì sao ta tin được cuốn sổ đã xếp thứ tự? Hãy đọc kỹ một câu: *Nếu thuyền có trong sổ thì thuyền nằm ở phần không có mèo.* Trước lần nhìn đầu tiên, câu này đúng, vì mèo còn nằm dưới gầm bếp, và phần không có mèo là cả cuốn sổ. Mỗi lần nhìn đều giữ cho câu ấy đúng. Nếu số ở giữa nhỏ quá thì mọi số bên trái còn nhỏ hơn, mèo cứ việc ngồi lên hết. Nếu số ở giữa lớn quá thì các số bên phải cũng vậy. Đến khi chẳng còn số nào, câu ấy cho biết thuyền không có trong sổ.

Mỗi lần nhìn rồi bỏ đi một nửa là một vòng. Một câu đúng từ trước vòng đầu tiên, và sau mỗi vòng vẫn còn đúng, gọi là một **bất biến vòng lặp**. Muốn chắc chắn về một cách làm lặp đi lặp lại, người ta thường đi tìm một câu như thế. Với cuốn sổ ghi theo thứ tự vào cảng, câu ấy hỏng ngay ở lần nhìn đầu. Bên trái 42 có một số lớn hơn 42, và đó chính là 58.

## Mười lần nhìn

Bây giờ đến lời hứa. Với cuốn sổ đã xếp thứ tự, nhiều nhất phải nhìn mấy lần? Có 15 số, bỏ số ở giữa thì mỗi bên còn 7. Có 16 số thì hai số cùng đứng giữa, và Alice luôn lấy số bên phải trong hai số ấy. Khi đó bên trái còn 8, bên phải còn 7. Bên nhiều hơn cũng không bao giờ quá một nửa số ban đầu.

![Hình 6. Bỏ số ở giữa thì không bên nào dài quá một nửa: 15 thành 7 và 7, còn 16 thành 8 và 7.](figs/06-vi.svg)

Vậy từ 1000 thuyền, sau một lần nhìn chỉ còn nhiều nhất 500, rồi 250, rồi 125. Một nửa của 125 không phải số nguyên, nên còn nhiều nhất 62, rồi 31, 15, 7, 3, 1 và 0. Tất cả là mười lần nhìn. Nếu hỏi một chiếc thuyền có số hiệu nhỏ hơn mọi số trong sổ thì phải nhìn đủ mười lần: lần nào cũng sang trái, mà bên trái không bao giờ là bên ngắn hơn.

![Hình 7. Số thuyền nhiều nhất có thể còn lại sau mỗi lần nhìn. Sau mười lần thì hết.](figs/07-vi.svg)

Câu hỏi "chia đôi $n$ được mấy lần thì hết?" có một câu trả lời ngắn. Logarit $\log_2n$ cho biết phải lấy 2 lũy thừa bao nhiêu thì được $n$. Vì $2^9=512$ và $2^{10}=1024$ nên $\log_21000$ nằm giữa 9 và 10. Làm tròn xuống thì được 9, nghĩa là chia đôi 9 lần thì từ 1000 chiếc còn lại một chiếc. Trong dãy số ở trên, đó là quãng từ 1000 đến 1. Nhưng chiếc cuối cùng ấy cũng phải nhìn, nên cần thêm một lần:

$$T(n)=\lfloor\log_2n\rfloor+1$$

Hai cái ngoặc có chân nghĩa là "làm tròn xuống thành số nguyên". Với cuốn sổ có một triệu chiếc thuyền, công thức cho 20.

| Số thuyền trong sổ | Đọc từng hàng, nhiều nhất | Nhìn vào giữa, nhiều nhất |
|---:|---:|---:|
| 15 | 15 | 4 |
| 1000 | 1000 | 10 |
| 1 000 000 | 1 000 000 | 20 |

Với một triệu chiếc thuyền, bác hoa tiêu nhanh mắt mà đọc từng hàng thì mất tới 250 000 giây, khoảng 69 tiếng. Còn Oliver, tay lần từng số trong cuốn sổ đã xếp thứ tự, chỉ 20 giây là xong.

## Con đường đã đi

![Hình 8. Từ những phút đến mười lần nhìn.](figs/08-vi.svg)

Ông khách đã có câu trả lời, còn bác hoa tiêu bước xuống thuyền. Muộn quá rồi, bác đành bỏ ba bến cuối. Alice cất cả hai cuốn sổ. Cô tự hỏi ai đã chép cuốn thứ hai, và người ấy đã mất bao nhiêu buổi tối.

::: {.verse}
**Mười lần nhìn**

| Nghìn thuyền trong một cuốn dày,
| Đọc từ đầu sổ, gặp may mới gần.
| Rủi thì đọc đủ nghìn lần,
| Mắt tinh cũng chẳng bớt phần nào đâu.
| Sổ theo thứ tự trước sau,
| Mở trang chính giữa, bỏ mau nửa rồi.
| Nửa còn lại, lại chia đôi,
| Mười lần là hết, trả lời được ngay.
:::

Trên đường về, Oliver nảy ra một ý. Nếu bác hoa tiêu tìm được một người đọc nhanh gấp ba lần bác, liệu bác có còn cần một cách tìm tốt hơn nữa không?

## Bí mật toán học

> **Thuật toán** là một danh sách hữu hạn những lời chỉ dẫn, đi từ dữ liệu vào, chẳng hạn một danh sách và một con số, đến câu trả lời. **Thời gian chạy** $T(n)$ là số bước nhiều nhất mà thuật toán cần khi dữ liệu vào có kích thước $n$.
>
> **Đọc từng hàng** một danh sách gồm $n$ số cần nhiều nhất $n$ lần nhìn. Nếu số cần tìm có trong danh sách và ở vị trí nào cũng dễ như nhau thì trung bình cần $\dfrac{n+1}2$ lần.
>
> **Tìm kiếm nhị phân** đòi hỏi danh sách đã xếp thứ tự. Cách này cần nhiều nhất $\lfloor\log_2n\rfloor+1$ lần nhìn, với $n\ge1$.
>
> **Vì sao đúng:** câu "nếu số cần tìm có trong danh sách thì số ấy nằm ở phần còn lại" đúng lúc bắt đầu, và mỗi lần nhìn đều giữ cho câu ấy đúng. Một câu như thế gọi là **bất biến vòng lặp**.

Cách đọc các ký hiệu: $T(n)$ đọc là "T của n", là một con số tùy theo $n$, đừng đọc thành $T$ nhân $n$. $\log_2n$ là số $k$ sao cho $2^k=n$. Cặp ngoặc $\lfloor\ \rfloor$ làm tròn xuống, nên $\lfloor9{,}97\rfloor=9$. Trong công thức trung bình, $n+1$ là số lần nhìn của hàng đầu và hàng cuối cộng lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bước | Một lần nhìn một con số | Đo cách làm chứ không đo người làm |
| Thời gian chạy | Ông khách kém may | Một lời hứa đúng với mọi dữ liệu vào |
| Tìm kiếm nhị phân | Băng giấy bị chia đôi | Tìm một tên giữa rất nhiều tên |
| Bất biến vòng lặp | Lời hứa của con mèo | Chắc chắn về một cách làm lặp đi lặp lại |
| Logarit | Mười lần chia đôi từ 1000 | Đếm số vòng |

## Thử nghĩ xem

1. Một cuốn sổ đã xếp thứ tự có 2000 chiếc thuyền. Tìm kiếm nhị phân cần nhiều nhất mấy lần nhìn?
2. Bác hoa tiêu tìm thuyền 14 trên băng giấy đã xếp thứ tự ở Hình 4. Bác nhìn thấy lần lượt những số nào?
3. Trong một cuốn sổ xếp theo số hiệu, có hai số đứng cạnh nhau bị chép đổi chỗ. Tìm kiếm nhị phân có thể sai không?

::: {.answers}
**Lời giải.** 1. Mười một. Số thuyền gấp đôi thì chỉ thêm một lần nhìn, vì lần đầu đã bỏ đi một nửa. 2. Đầu tiên là 42, rồi 21, rồi 8, rồi 14. 3. Có. Nếu trên băng giấy 42 và 49 đổi chỗ cho nhau thì lần đầu nhìn vào giữa sẽ thấy 49. Ai tìm 42 sẽ sang trái, trong khi 42 nằm bên phải.
:::

## Ghi chú lịch sử

**Một lỗi sống chín năm.** Năm 2006, Joshua Bloch ở Google viết về một lỗi trong chương trình tìm kiếm nhị phân do chính ông viết cho thư viện Java. Lỗi ấy đã nằm đó khoảng chín năm. Chương trình tìm chỗ giữa bằng cách cộng hai đầu lại rồi chia đôi. Khi danh sách có chừng một tỉ mục trở lên, tổng ấy có thể vượt quá số lớn nhất mà chương trình chứa được. Khi đó tổng biến thành số âm, và việc tìm kiếm bị ngắt giữa chừng. Cách chữa là lấy đầu bên trái cộng với một nửa của hiệu hai đầu. Bloch cũng dẫn lời Jon Bentley: chương trình tìm kiếm nhị phân đầu tiên được công bố năm 1946, còn chương trình đầu tiên chạy đúng với mọi kích thước thì đến năm 1962 mới có.

*Nguồn: J. Bloch, "Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken", Google Research Blog, ngày 2 tháng 6 năm 2006.*
