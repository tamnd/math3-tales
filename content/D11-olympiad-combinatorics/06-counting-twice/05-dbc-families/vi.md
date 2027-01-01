---
title: Lập được mấy đội?
form: 2
quote: "Chúng tôi là bảy người trong cái tháp, và mười một người trên hóa đơn."
by: "Người đứng trên cùng của cái tháp"
---

Vào cái năm có đoàn xiếc, nhà hát đã trả tiền hai lần cho cùng mấy người. Họ ký tên một lần là cả cái tháp người, rồi ký lần nữa là nửa dưới của chính cái tháp ấy, và đến khi tiền đi mất chị thu ngân mới biết. Từ hôm đó, hễ đọc danh sách đội nào là chị cầm theo một cây thước.

Lần này có bốn người muốn chơi: Alice, Oliver, giáo sư Abel và chính chị thu ngân, vì còn thiếu người thứ tư. Cứ mỗi đội ghi trong sổ của chị, nhà hát trả một đồng xu. Chị đọc to những điều được phép ghi:

- Mỗi đội gồm một hay nhiều người trong bốn người. Hai đội có thể có người chung, và một người muốn chơi cho bao nhiêu đội cũng được.
- Nhưng không đội nào trong sổ được nằm gọn trong một đội khác. Nếu Alice và Oliver là một đội thì một mình Alice không được là một đội nữa, và Alice, Oliver với giáo sư cũng không.

Chị chỉ viết chữ tắt: A là Alice, O là Oliver, G là giáo sư, T là thu ngân. Có thể có $15$ đội: bốn đội một người, sáu đội hai người, bốn đội ba người, và một đội gồm tất cả.

![Hình 1. Mười lăm đội. Mỗi đội được nối với những đội có thêm đúng một người. Từ một đội cứ đi lên theo các đoạn nối thì gặp những đội chứa đội ấy. Sáu cặp có màu xanh.](figs/01-vi.svg)

Bốn người đều thích tiền xu thì ai cũng muốn lập càng nhiều đội càng tốt. Bạn hãy viết mười lăm đội lên mười lăm mẩu giấy, chọn ra một số, rồi bỏ đi đội nào nằm trong đội khác. Giữ lại được nhiều nhất mấy đội?

## Lấy hết các cặp, rồi sao nữa

Hai đội khác nhau mà đông bằng nhau thì không bao giờ nằm trong nhau. Vậy cả sáu cặp đều ghi được vào sổ, thế là có sáu đồng xu. Các đội ba người chỉ cho bốn đồng, các đội một người cũng thế.

Trộn đội lớn với đội nhỏ thì có hơn không? Oliver bắt đầu từ sáu cặp và muốn ghi thêm đội AOG. Khi ấy AO, AG và OG phải ra, vì nằm trong đội này. Một đội vào, ba đội ra, còn lại bốn. Cậu ghi thêm một đội ba người nữa, trong sổ còn ba đội. Thêm đội thứ ba thì vẫn là ba, và thêm cả bốn đội ba người thì trở lại thành bốn. Vậy cứ trộn là thiệt, Oliver nói, và sáu là số lớn nhất.

Đó đúng là số lớn nhất, rồi ta sẽ thấy. Nhưng cậu đã xem những gì? Cậu mới thử những cuốn sổ bắt đầu bằng sáu cặp rồi ghi thêm đội ba người. Những cuốn sổ có đội một người thì cậu chưa thử, những cuốn sổ bắt đầu kiểu khác cũng chưa. Với $15$ đội thì có $2^{15}=32\,768$ cách chọn. Chẳng ai muốn xem hết chừng ấy, mà với năm người thì có hơn hai tỉ cách.

Có thể đếm, nhưng đếm cái gì? Các đội to nhỏ khác nhau, và chưa rõ một đội ba người thì đáng mấy cặp.

## Hãy đứng xếp hàng

Chị thu ngân tìm ra một cái cân ngay trong việc hằng ngày của mình. Ai muốn nhận tiền thì phải xếp hàng. Cứ đi từ đầu hàng trở xuống: một người đầu, hai người đầu, ba người đầu. Mỗi bước nhóm ấy thêm đúng một người, nên chỉ gặp những đội nằm trong nhau. Mà đó chính là những đội không được cùng ghi trong sổ. Bốn người thì có $24$ cách đứng thành một hàng dọc.

Lấy một hàng người bất kỳ và nhìn vào phía đầu hàng. Ta nói một đội **đứng đầu hàng** nếu các thành viên của đội chiếm những chỗ đầu tiên, ai trước ai sau cũng được. Trong hàng người O, A, T, G thì đội O đứng đầu hàng. Đội AO cũng đứng đầu hàng, vì hai người này chiếm hai chỗ đầu. Đội AOT cũng vậy, và cả đội bốn người cũng vậy. Đội AT thì không, vì có Oliver đứng trước Alice.

![Hình 2. Hàng người O, A, T, G. Có bốn đội đứng đầu hàng này, và mỗi đội nằm trong đội dài hơn kế tiếp.](figs/02-vi.svg)

Bây giờ hãy nhìn bốn đội ấy. Đội này nằm gọn trong đội kia. Ở hàng người nào cũng phải như vậy: trong hai đội cùng đứng đầu một hàng, đội ít người hơn chiếm những chỗ đầu tiên, còn đội kia chiếm đúng những chỗ ấy và thêm vài chỗ nữa. Vậy nếu hai đội cùng đứng đầu một hàng người thì đội này nằm trong đội kia.

Chị thu ngân đặt cây thước xuống. Trong sổ của chị không có đội nào nằm trong đội khác. Vậy không hàng người nào có hai đội trong sổ cùng đứng đầu. Mỗi đội trong sổ có những hàng người của riêng mình, và không đội nào khác trong sổ lấy được.

## Giá của một đội

Vậy là có một kho $24$ hàng người, và mỗi đội lấy đi một phần của kho. Mỗi đội lấy bao nhiêu?

![Hình 3. Những hàng người có cặp AO đứng đầu, rồi những hàng có một mình Alice đứng đầu, rồi những hàng có đội AOG đứng đầu. Có bốn, sáu và sáu hàng người.](figs/03-vi.svg)

Cặp AO có hai cách chiếm hai chỗ đầu, là AO và OA. Hai người còn lại đứng phía sau, cũng có hai cách. Vậy là $2\cdot2=4$ hàng người. Một mình Alice chiếm chỗ đầu thì có một cách, và ba người phía sau đứng được theo $3\cdot2\cdot1=6$ cách. Một đội ba người chiếm ba chỗ đầu theo sáu cách, và còn một người đứng cuối. Cả bốn người họp thành một đội thì hàng người nào cũng là của họ.

| Số người của đội | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Số cách đứng phía trước | 1 | 2 | 6 | 24 |
| Số cách đứng phía sau | 6 | 2 | 1 | 1 |
| Số hàng người mà đội lấy đi | 6 | 4 | 6 | 24 |

Chính giáo sư là người nhận xét rằng thế là mỗi đội đã có giá. Cặp là đội rẻ nhất, giá bốn hàng người. Có $24$ hàng người, và không hàng nào được bán hai lần. Vậy trong sổ có nhiều nhất $24:4=6$ đội, dù mỗi đội có bao nhiêu người đi nữa. Chặn trên đã có, và sáu cặp đạt được chặn trên ấy.

Ta còn biết thêm một điều. Nếu có sáu đội thì kho đã hết sạch, nên đội nào cũng phải thuộc loại rẻ nhất. Vậy sáu cặp là cuốn sổ duy nhất có sáu đội.

::: {.verse}
**Hóa đơn của đoàn xiếc**

| Bảy người đứng giữa không trung,
| Tiền xin bảy suất, trả chung một lần.
| Ba người đỡ ở dưới chân,
| Xin thêm ba suất, cũng cần ăn no.
| Một người trên đỉnh tháp to,
| Lại thêm một suất, khỏi lo tính gì.
| Chị mau trả nốt tiền đi,
| Để lâu, cả nhóm lại thì thêm đông.
:::

## Lại tờ bảng nét gạch

Chị thu ngân muốn nhìn thấy điều này bằng nét gạch. Chị kẻ mỗi hàng cho một đối tượng loại thứ nhất, mỗi cột cho một đối tượng loại thứ hai. Ở đây, hàng của bảng là các đội trong một cuốn sổ, cột là $24$ hàng người. Một nét gạch có nghĩa là: đội này đứng đầu hàng người này.

![Hình 4. Tờ bảng của sáu cặp. Trên mỗi cột là hàng người của cột ấy, đọc từ trên xuống, đầu hàng ở trên cùng. Mỗi hàng của bảng có bốn nét gạch, mỗi cột trong 24 cột có một nét. Không còn thừa gì.](figs/04-vi.svg)

Cộng ngang thì được giá của các đội. Cộng dọc thì không cột nào được có quá một nét. Đó là toàn bộ quy tắc của cuốn sổ, nói bằng ngôn ngữ của tờ bảng. Rồi Alice vẽ một cuốn sổ có đội to đội nhỏ: một mình cô, và ba cặp không có cô.

![Hình 5. Tờ bảng của cuốn sổ gồm A, OG, OT, GT. Cuốn sổ này dùng 18 hàng người. Sáu cột bỏ trống, là những hàng người có O, G hay T đứng đầu rồi đến Alice, thế mà không thêm được đội nào nữa.](figs/05-vi.svg)

Cuốn sổ này dùng $6+4+4+4=18$ hàng người, còn lại sáu. Chừng ấy đủ trả cho một cặp nữa. Nhưng không thêm được đội nào. Đội nào có Alice thì chứa đội A, còn đội nào không có cô thì nằm trong một cặp trong sổ hoặc chứa một cặp trong sổ. Vậy chặn trên chỉ cho biết có nhiều nhất bao nhiêu đội. Không phải cuốn sổ nào cũng ghi thêm được cho đến con số ấy.

Đông người hơn thì kho lớn hơn, và đội rẻ nhất là đội gồm một nửa số người, hoặc gần một nửa nhất.

| Số người | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| Số hàng người | 2 | 6 | 24 | 120 | 720 |
| Giá của đội rẻ nhất | 1 | 2 | 4 | 12 | 36 |
| Số đội trong sổ, nhiều nhất | 2 | 3 | 6 | 10 | 20 |

## Khi các hàng người chẳng giúp được gì

Dấu hiệu của loại câu đố này là câu "không cái nào chứa cái nào". Khi ấy ta tìm một cái kho chung, sao cho mỗi đối tượng lấy phần của mình và không phần nào bị phát hai lần. Rồi ta hỏi đối tượng nào rẻ nhất.

Đổi câu ấy đi thì cái kho thành vô dụng. Giả sử quy tắc là hai đội bất kỳ trong sổ phải có ít nhất một người chung. Bây giờ A, AO, AOG và AOGT được phép cùng nằm trong sổ, mà cả bốn đội đều đứng đầu cùng một hàng người. Một hàng người có thể bị bán bốn lần, nên $24$ hàng người chẳng nói lên điều gì.

Ở đây có một tờ bảng khác giúp được, mà lại rất ngắn. Đặt mỗi đội bên cạnh đội gồm tất cả những người còn lại: A bên cạnh OGT, AO bên cạnh GT.

![Hình 6. Mỗi đội đứng cạnh những người còn lại. Ô đậm trong mỗi đôi là đội có Alice. Hai đội trong một đôi không có ai chung.](figs/06-vi.svg)

Nếu tính thêm cả đội rỗng, đứng cạnh AOGT, thì có $16$ đội chia thành tám đôi. Hai đội trong một đôi không có ai chung, nên nhiều nhất một đội được ghi vào sổ. Vậy có nhiều nhất tám đội. Và tám đội là được: lấy tất cả các đội có Alice. Cô bé thấy quy tắc này hay hơn quy tắc đầu nhiều.

## Con đường đã đi

![Hình 7. Từ cái tháp người được trả tiền hai lần đến cái kho 24 hàng người.](figs/07-vi.svg)

Chị thu ngân trả sáu đồng xu cho sáu cặp, trong đó ba đồng là cho những cặp có chính chị. Sáu đồng ấy chị cộng hai lượt, một lượt ngang, một lượt dọc. Trên bìa cuốn sổ, chị dán một mẩu giấy.

::: {.verse}
**Trên bìa cuốn sổ**

| Hàng người cất cả vào kho,
| Đội nào cũng có phần cho riêng mình.
| Giá tiền tính thật phân minh,
| Hàng người chẳng bán linh tinh hai lần.
| Cặp nào cũng chỉ bốn phần,
| Đem kho chia bốn, khỏi cần thử chi.
| Sáu là nhiều nhất, dẫu khi
| Trộn to lẫn nhỏ, có gì hơn đâu.
:::

Phòng của chị dạo này hơi chật. Trên bàn có mấy sợi dây, có chiếc đĩa ghi bảy con số quanh vành, và một cái giá treo áo đứng giữ cửa. Chị bảo những thứ ấy không phải chỉ để nhìn. Trong các tờ bảng của chị, tờ nào ta tự tay làm được bằng những thứ có sẵn trong bếp?

## Bí mật toán học

> **Họ các tập hợp mà không tập hợp nào chứa một tập hợp khác.** Lấy một họ gồm $m$ tập hợp chọn từ $n$ vật, sao cho không tập hợp nào của họ nằm trong một tập hợp khác của họ. Nếu các tập hợp có $k_1,\dots,k_m$ phần tử thì
>
> $$\sum_{i=1}^m k_i!\,(n-k_i)!\le n!.$$
>
> Chia cho $n!$ ta được $\sum_{i=1}^m \frac1{\binom n{k_i}}\le1$. Số $\binom nk$ lớn nhất khi $k=\lfloor\frac n2\rfloor$. Vậy
>
> $$m\le\binom n{\lfloor n/2\rfloor},$$
>
> và họ gồm tất cả các tập hợp có $\lfloor\frac n2\rfloor$ phần tử đạt được chặn trên này.

Ở đây $n!$ là số hàng người có thể xếp từ $n$ người, và $k!\,(n-k)!$ là giá của một tập hợp có $k$ phần tử. Ký hiệu $\binom nk=\frac{n!}{k!\,(n-k)!}$ là số tập hợp có $k$ phần tử, còn $\lfloor\frac n2\rfloor$ là một nửa của $n$, làm tròn xuống. Đi từ $k$ đến $k+1$ phần tử thì số $\binom nk$ được nhân với $\frac{n-k}{k+1}$. Thừa số này không nhỏ hơn $1$ chừng nào $k+1\le n-k$, nên các số ấy tăng cho đến giữa rồi giảm. Một họ mà không tập hợp nào chứa một tập hợp khác của họ gọi là một **phản xích**, và chặn trên này là định lý Sperner.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một cái kho chung | 24 hàng người | So sánh những thứ to nhỏ khác nhau |
| Đứng đầu hàng | O, rồi AO, rồi AOT | Gắn mỗi đội với một số hàng người |
| Không hàng người nào thuộc về hai đội | Hai đội đứng đầu thì lồng vào nhau | Biết rằng không cột nào có hai nét gạch |
| Giá rẻ nhất | Một cặp chỉ lấy bốn hàng người | Được nhiều nhất $24:4$ đội |
| Kho hết sạch | Sáu cặp, không cột nào trống | Biết rằng chỉ có một cuốn sổ tốt nhất |
| Một đội và những người còn lại | Tám đôi | Dùng khi các hàng người không giúp được |

## Thử nghĩ xem

1. Năm người lập đội. Trong $120$ hàng người, một đội có một, hai, ba, bốn hay năm người lấy đi bao nhiêu hàng? Trong sổ có nhiều nhất mấy đội, và những cuốn sổ nào đạt được con số ấy?
2. Trong sổ có hai đội A và OGT. Hai đội này lấy đi bao nhiêu hàng người? Có thêm được đội nào nữa không?
3. Mười người lập đội, nhưng mỗi đội chỉ được có nhiều nhất ba người, và vẫn không đội nào được nằm trong đội khác. Có thể có nhiều nhất bao nhiêu đội?

::: {.answers}
**Lời giải.** 1. Giá lần lượt là $24$, $12$, $12$, $24$ và $120$. Vậy có nhiều nhất $120:12=10$ đội. Tất cả các cặp đạt được con số ấy, và tất cả các đội ba người cũng đạt được. Trộn lẫn thì không. Có mười đội thì hàng người nào cũng đã bị lấy. Nếu thiếu một cặp, hãy xem những hàng người bắt đầu bằng hai người ấy rồi đến một người thứ ba. Chỉ đội gồm ba người này mới lấy được những hàng ấy, nên đội có trong sổ, dù người thứ ba là ai. Khi đó mọi cặp nằm trong một đội như thế cũng thiếu, và với những cặp này lại đúng như vậy. Cứ thế, thiếu một cặp thì thiếu mọi cặp. 2. Hai đội lấy $6+6=12$ hàng người, còn lại mười hai. Nhưng không thêm được đội nào: đội có Alice thì chứa A, đội không có Alice thì nằm trong OGT. Vậy một cuốn sổ có thể đã đầy mà vẫn còn kém xa cuốn lớn nhất. 3. Giá là $1\cdot9!$, $2\cdot8!$ và $6\cdot7!$, tức là $362\,880$, $80\,640$ và $30\,240$. Trong các đội được phép, đội ba người là rẻ nhất. Vậy có nhiều nhất $\frac{10!}{30\,240}=120$ đội, và đó là tất cả các đội ba người.
:::

## Ghi chú lịch sử

**Bài báo ngắn của một sinh viên.** Emanuel Sperner sinh năm 1905 ở Waltdorf, vùng Silesia, và khi rời trường phổ thông ông đã học sáu thứ tiếng. Tháng 2 năm 1927, khi còn là sinh viên ở Hamburg, ông gửi một bài báo đến tạp chí Mathematische Zeitschrift. Tên bài báo có nghĩa là "Một định lý về các tập con của một tập hợp hữu hạn", và bài được in đầu năm 1928. Trong bài có câu trả lời cho câu hỏi của chị thu ngân, với số người bất kỳ. Ngày 15 tháng 11 năm 1928, ông nhận bằng tiến sĩ, và về sau ông chủ yếu nghiên cứu cơ sở hình học.

*Nguồn: J. J. O'Connor và E. F. Robertson, [Emanuel Sperner](https://mathshistory.st-andrews.ac.uk/Biographies/Sperner/), kho tư liệu lịch sử toán học MacTutor.*
