---
title: Cánh cổng có hai lỗ khóa
form: 2
quote: "Bên nào cũng hỏi tôi bên nào là mặt trước. Với bên nào tôi cũng đáp: bên ấy."
by: "Cánh cổng vườn, nói riêng"
---

Bức tường trong vườn đã cũ đến nỗi chẳng ai còn nhớ nó che cho bên nào khỏi bên nào.

Bên đông có những ngôi nhà nhỏ mang tên Đông 0, Đông 1, Đông 2, ..., thành một dãy vô tận. Bên tây có Tây 0, Tây 1, Tây 2, ... Nhà nào cũng có một chiếc chìa khóa treo trên đinh. Sau bữa trưa, bốn người đi từng nhà để thử chìa. Chìa treo trong nhà Đông 3 mở nhà Tây 6. Chìa treo trong nhà Tây 5 mở nhà Đông 10. Đến giờ uống trà thì quy luật đã rõ: chìa nào cũng mở ngôi nhà ở bên kia mang số gấp đôi.

| Chìa treo trong nhà số | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| ở bên đông mở nhà Tây | 0 | 2 | 4 | 6 | 8 | 10 |
| ở bên tây mở nhà Đông | 0 | 2 | 4 | 6 | 8 | 10 |

![Hình 1. Chìa treo ở bên đông chỉ mở những nhà số chẵn ở bên tây, và theo chiều ngược lại cũng vậy. Chìa trong các nhà 4, 5, 6 và 7 mở những nhà nằm ngoài hình.](figs/01-vi.svg)

Mọi nhà bên đông gộp lại cũng chỉ với tới các số chẵn ở bên tây. Tây 1, Tây 3, Tây 5 không có chìa nào mở. Vậy là bên tây lớn gấp đôi, Oliver bảo. Rồi cậu đi vòng qua bức tường, thấy ở mặt sau cũng y như thế, và bây giờ bên đông lại lớn gấp đôi bên tây. Cậu ngồi phịch xuống cỏ.

Thật ra cậu đã thấy gì? Mỗi nhà bên đông có riêng một nhà ở bên tây, đó là nhà mà chiếc chìa treo trong nó mở được. Khi ấy ta nói bên đông **không lớn hơn** bên tây. Nói thế chỉ có nghĩa là bên đông *xếp vừa* vào bên tây, mỗi nhà một chỗ riêng. Và bên tây cũng không lớn hơn bên đông.

Với các số hữu hạn thì chuyện này xong ngay. Nếu số thứ nhất không lớn hơn số thứ hai, và số thứ hai không lớn hơn số thứ nhất, thì hai số bằng nhau. Nhưng ở đây bên nào cũng thừa ra những ngôi nhà, và các dãy vô tận đã từng làm ta bất ngờ. Nhìn số trên cửa thì dễ thôi: Đông 0 với Tây 0, Đông 1 với Tây 1, và cứ thế. Nhưng phần lớn các tập hợp không có số ghi trên cửa. Nếu chỉ dựa vào những chiếc chìa thì có ghép cặp được các ngôi nhà không?

## Chiếc chìa bạc

Giữa bức tường là một cánh cổng có hai lỗ khóa, một ở mặt đông, một ở mặt tây. Bên cạnh treo một chiếc chìa bằng bạc, kèm một tấm nhãn chữ nhỏ.

*Hãy ghép cho các nhà bạn cặp ở bên kia, mỗi nhà không quá một bạn cặp. Trong mỗi cặp, chìa treo trong nhà này phải mở được nhà kia. Tôi xoay được ở mặt đông nếu bên đông không nhà nào lẻ loi. Tôi xoay được ở mặt tây nếu bên tây không nhà nào lẻ loi. Muốn mở cổng phải được cả hai.*

Oliver nhanh tay. Cậu ghép mỗi nhà bên đông với nhà mà chìa treo trong nó mở được: Đông 1 với Tây 2, Đông 2 với Tây 4, và cứ theo cách ấy. Chiếc chìa bạc xoay được ở mặt đông. Ở mặt tây nó không nhúc nhích, vì Tây 1 lẻ loi, Tây 3 cũng vậy. Cậu bèn chỉ dùng chìa treo ở bên tây. Bây giờ mặt tây xoay được, còn mặt kia thì không.

Vậy phải dùng một số chìa treo ở bên đông và một số chìa treo ở bên tây. Nhưng là những chìa nào? Cậu dùng chìa treo trong Đông 1, thế là Đông 1 ghép cặp với Tây 2. Cậu ghép Đông 2 với Tây 1, vì chìa trong Tây 1 mở Đông 2. Còn Đông 4? Chìa mở Đông 4 treo trong Tây 2, mà Tây 2 đã có bạn cặp. Vậy phải dùng chìa treo trong Đông 4, và Đông 4 được ghép với Tây 8. Rồi rắc rối ấy lặp lại với Đông 16, vì chìa mở nhà này treo trong Tây 8.

"Cái này kéo theo cái kia," Alice nói. Cô bé nói đúng, vì những chiếc chìa móc vào nhau như các mắt của một sợi xích.

::: {.verse}
**Chìa treo trên đinh**

| Nhà nào cũng một chìa treo,
| Mở nhà bên nọ, khỏi leo tường cao.
| Vào đi, chìa nữa đón chào,
| Cứ theo chìa ấy đi vào mênh mang.
|
| Quay lui theo dấu rõ ràng,
| Mỗi nhà nhiều nhất một đàng lùi thôi.
| Cho nên đường chẳng rẽ đôi,
| Nhà đầu chuỗi, khóa mồ côi không chìa.
:::

## Lần theo một chuỗi

Hãy lấy chìa trong nhà Đông 1. Chìa ấy mở Tây 2. Trong đó treo một chìa, và chìa này mở Đông 4. Trong đó lại treo một chìa, và chìa này mở Tây 8. Cứ thế không bao giờ hết, vì nhà nào cũng có một chìa.

Ta cũng lần ngược lại được. Chìa mở Đông 12 treo ở đâu? Chỉ ở Tây 6. Chìa mở Tây 6 treo ở đâu? Chỉ ở Đông 3. Còn chìa mở Đông 3? Không ở đâu cả. Vậy chuỗi này bắt đầu ở Đông 3.

![Hình 2. Bốn chuỗi và một vòng kín. Nhà bên đông vẽ vuông, nhà bên tây vẽ tròn. Mỗi chuỗi bắt đầu ở một nhà không có chìa nào mở.](figs/02-vi.svg)

Mọi chuyện dựa trên hai điều. Mỗi nhà treo đúng một chìa, nên có đúng một lối đi tiếp. Và không có hai chìa nào mở cùng một nhà, nên có không quá một lối quay lui. Một chuỗi không bao giờ rẽ nhánh, và hai chuỗi không bao giờ gặp nhau. Vậy mỗi ngôi nhà trong vườn thuộc đúng một chuỗi.

Nếu lần ngược một chuỗi đến hết mức thì ta gặp gì? Hoặc ta đến một nhà không có chìa nào mở, ở bên đông hay ở bên tây. Hoặc ta lùi mãi mà không gặp nhà đầu tiên. Hoặc ta đi một vòng về chỗ cũ. Trong vườn này, số 0 là như thế: chìa treo trong Đông 0 mở Tây 0, và chìa treo trong Tây 0 mở Đông 0. Chuỗi không có nhà đầu tiên thì ở đây không có, vì ngoài số 0 không số nào chia đôi mãi được. Ở một khu vườn khác thì có thể có, chẳng hạn khi chìa nào cũng mở số kế tiếp, và các số âm cũng có nhà.

## Cắt thành từng cặp

Bây giờ ta xét riêng từng chuỗi. Các nhà trong chuỗi lần lượt nằm bên đông rồi bên tây. Vậy có thể cắt chuỗi thành từng khúc hai nhà, và mỗi khúc là một cặp có chìa.

Chỉ cần cắt cho đúng chỗ. Giả sử một chuỗi bắt đầu ở bên đông: Đông 1, Tây 2, Đông 4, Tây 8. Nếu bắt đầu cắt từ nhà đầu tiên thì các cặp là Đông 1 với Tây 2, Đông 4 với Tây 8, ..., và không ai bị sót. Còn nếu ghép Tây 2 với Đông 4 thì Đông 1 đứng một mình, mà chẳng còn chìa nào khác mở nó.

![Hình 3. Cùng một chuỗi, hai cách cắt. Ở trên, cắt từ nhà đầu tiên. Ở dưới, nhà đầu tiên bị bỏ lại một mình.](figs/03-vi.svg)

Vậy hãy bắt đầu với ngôi nhà ít lựa chọn nhất. Chuỗi bắt đầu ở bên đông thì ta dùng những chìa treo ở bên đông. Chuỗi bắt đầu ở bên tây thì ta dùng những chìa treo ở bên tây. Nếu chuỗi không có nhà đầu tiên, hoặc là vòng kín, thì cách nào cũng được, và ta quy ước dùng chìa treo ở bên đông.

| Chuỗi bắt đầu | Dùng chìa treo ở bên nào? | Ví dụ |
|---|---|---|
| ở bên đông | bên đông | Đông 1 với Tây 2, Đông 4 với Tây 8 |
| ở bên tây | bên tây | Tây 1 với Đông 2, Tây 4 với Đông 8 |
| không ở đâu, vì lùi mãi không hết | bên đông | vườn này không có |
| không ở đâu, vì là vòng kín | bên đông | Đông 0 với Tây 0 |

![Hình 4. Bốn loại chuỗi và các cặp của chúng. Khung xám cho biết hai nhà nào là một cặp.](figs/04-vi.svg)

Alice đi dọc dãy nhà và ghi lại các bạn cặp.

| Đông | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bạn cặp ở bên tây | 0 | 2 | 1 | 6 | 8 | 10 | 3 | 14 | 4 |

Dãy số này trông không đẹp. Nhưng nhà nào bên đông cũng có bạn cặp, nhà nào bên tây cũng thế, vì mỗi nhà nằm trong một chuỗi, và chuỗi nào cũng được cắt không sót nhà nào. Chiếc chìa bạc xoay được ở mặt này, rồi xoay được ở mặt kia. Cánh cổng mở ra với một tiếng than dài, và đằng sau là nửa vườn bên kia, nơi họ đã đi tới đi lui suốt buổi chiều.

Trong lý lẽ trên không có chỗ nào nhắc đến gấp đôi. Ta chỉ dùng hai điều: mỗi nhà có một chìa, và không có hai chìa nào mở cùng một nhà. Vậy nó đúng với mọi tập hợp. Nếu mỗi tập hợp trong hai tập hợp đều xếp vừa vào tập hợp kia, mỗi phần tử một chỗ riêng, thì chúng cùng cỡ. Đó là **định lý Schröder-Bernstein**. Dọc đường không ai phải lựa chọn gì: chỉ việc đi theo những chiếc chìa.

## Để làm gì

Tìm một phép ghép cặp thường khó, còn tìm hai cách xếp vừa thì dễ. Ba ví dụ sau cho thấy điều đó.

**Hai dải ruy băng.** Một dải kéo từ 0 đến 1, có cả hai điểm mút. Dải kia cũng thế nhưng bỏ hai điểm mút. Hai điểm mút sẽ ghép cặp với những số nào? Câu hỏi ấy khó. Bây giờ hãy hỏi theo cách mới. Dải không có điểm mút nằm sẵn trong dải kia. Còn dải có điểm mút, thu ngắn còn một nửa, thì nằm gọn ở giữa dải kia, từ $\frac14$ đến $\frac34$. Dải nào cũng xếp vừa vào dải kia, vậy chúng cùng cỡ.

![Hình 5. Dải ruy băng có hai điểm mút, thu ngắn còn một nửa, nằm gọn trong dải không có điểm mút. Số x đi đến một nửa của x cộng một phần tư.](figs/05-vi.svg)

**Phân số.** Cho mỗi phân số dương tối giản nhận một số tự nhiên: $\frac23$ nhận $2^2\cdot3^3=4\cdot27=108$. Mỗi số chỉ phân tích thành các số nguyên tố theo một cách, nên không có hai phân số nào nhận cùng một số. Ngược lại, các số tự nhiên xếp vừa vào các phân số dương: 0, 1, 2 đi đến $\frac11,\frac21,\frac31$. Vậy hai bên cùng cỡ, và con mèo chẳng cần đi bước nào.

**Các số và các điệu trống.** Từ mỗi điệu trống, dùng các chữ số của Oliver, ta làm ra một số nằm giữa 0 và 1: nghỉ thì ghi 4, gõ thì ghi 5. Điệu khác nhau cho số khác nhau. Theo chiều ngược lại, ta lấy hàng của mọi phân số, kể cả phân số âm. Số $x$ biến thành điệu gõ ở nhịp $k$ nếu phân số thứ $k$ trong hàng nhỏ hơn $x$. Giữa hai số khác nhau bao giờ cũng có một phân số (điều này ta tạm tin, Chương 1 của tập N1 chứng minh nó). Ví dụ, $\frac{101}{200}=0{,}505$ nằm giữa $0{,}5$ và $0{,}51$. Ở nhịp của phân số này, điệu của $0{,}5$ nghỉ, điệu của $0{,}51$ gõ, nên hai điệu khác nhau. Vậy các số trên trục số và các điệu trống cùng cỡ.

Phải cẩn thận một điều. Cần có một đường *đi* và một đường *về*. Các số tự nhiên xếp vừa vào trục số thành $0,1,2,\dots$, mà cũng xếp được thành $0,-1,-2,\dots$ Nhưng hai đường ấy cùng một chiều, nên chưa cho biết hai bên có cùng cỡ hay không.

## Con đường đã đi

![Hình 6. Cái gì dựa trên cái gì. Từ hai điều về những chiếc chìa ta có các chuỗi, rồi cắt chuỗi thành từng cặp.](figs/06-vi.svg)

Bác trực đêm tra dầu cho cánh cổng và đeo chiếc chìa bạc vào cổ, tuy chẳng còn gì phải khóa nữa.

::: {.verse}
**Cách cắt một chuỗi**

| Lần ngược về nhà đầu,
| Cửa không chìa nào mở.
| Cắt từ đấy thành đôi,
| Không nhà nào bị lỡ.
|
| Chuỗi vòng, hoặc lùi mãi
| Vẫn không thấy nhà đầu,
| Muốn cắt đâu cũng được,
| Nhà nào cũng có nhau.
:::

Bây giờ thì xếp được mọi cỡ lên kệ, Alice nói, cỡ nhỏ ở dưới, cỡ lớn ở trên. Đầu tiên là các cỡ 0, 1, 2 và mọi cỡ hữu hạn. Rồi đến cỡ của các căn phòng. Đâu đó phía trên là cỡ của các điệu trống, và trục số cũng cỡ ấy. Nhưng giữa các căn phòng và các điệu trống có còn cỡ nào không? Bác trực đêm ngừng tay tra dầu. Câu hỏi đó, bác chậm rãi nói, đã có người từng hỏi ở khách sạn này.

## Bí mật toán học

> **Không lớn hơn.** Ta viết $A\preceq B$ nếu có một đơn ánh từ $A$ vào $B$.
>
> **Định lý Schröder-Bernstein.** Nếu $A\preceq B$ và $B\preceq A$ thì $A$ và $B$ cùng lực lượng: $A\approx B$.
>
> **Phép ghép cặp.** Giả sử $f$ là đơn ánh từ $A$ vào $B$, và $g$ là đơn ánh từ $B$ vào $A$. Từ $x$ trong $A$, ta lần ngược chuỗi của nó. Khi đó
> $$h(x)=\begin{cases}g^{-1}(x)&\text{nếu chuỗi bắt đầu trong }B,\\ f(x)&\text{trong mọi trường hợp khác}\end{cases}$$
> là một phép ghép cặp giữa $A$ và $B$.
>
> **Trục số.** Ta có $[0;1]\approx(0;1)\approx\mathbb R\approx\mathcal P(\mathbb N)$.

Ở đây $A$ là bên đông, $B$ là bên tây. Chìa treo trong $x$ mở $f(x)$, còn $g^{-1}(x)$ là ngôi nhà treo chiếc chìa mở $x$. Nếu chuỗi bắt đầu trong $B$ thì $x$ không phải là nhà đầu tiên, nên có chiếc chìa ấy, và $g^{-1}(x)$ có nghĩa.

Ở dòng cuối, đoạn $[0;1]$ là dải ruy băng có hai điểm mút, khoảng $(0;1)$ là dải không có điểm mút. Truyện 10.1 đã cho thấy một khoảng cùng cỡ với cả trục số $\mathbb R$. Còn $\mathcal P(\mathbb N)$ là tập hợp mọi câu lạc bộ trong khách sạn, cũng là mọi điệu trống.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không lớn hơn | Mỗi nhà một chìa, không hai chìa chung một cửa | So sánh mà không cần ghép cặp |
| Chuỗi | Một lối đi tiếp, không quá một lối quay lui | Xếp mỗi nhà vào đúng một chuỗi |
| Cắt thành cặp | Bắt đầu ở nhà không có chìa nào mở | Không để ai lẻ loi |
| Định lý Schröder-Bernstein | Chiếc chìa bạc xoay được ở cả hai mặt | Có hai đơn ánh dễ tìm là biết cùng cỡ |
| Đủ cả hai chiều | Một đường đi và một đường về | Tránh một chứng minh chẳng nói lên gì |

## Thử nghĩ xem

1. Hãy lần ngược chuỗi từ Đông 12 và từ Đông 10. Bạn cặp của hai nhà ấy là những nhà nào?
2. Ở một khu vườn khác, chìa nào cũng mở số kế tiếp: Đông $n$ mở Tây $n+1$, và Tây $n$ mở Đông $n+1$. Có những chuỗi nào? Bạn cặp của Đông 0, 1, 2 và 3 là những nhà nào?
3. Giả sử cả hai bên chỉ có hữu hạn nhà, và hai điều về chìa khóa vẫn đúng. Vì sao chuỗi nào cũng là vòng kín?
4. Có người treo chìa sao cho hai chiếc mở cùng một nhà. Bước nào của lý lẽ bị hỏng?
5. Không cần tìm phép ghép cặp khó, hãy chứng tỏ rằng tập hợp điểm của một cái đĩa tròn và của một cái đĩa vuông có cùng lực lượng.

::: {.answers}
**Lời giải.** 1. Chìa mở Đông 12 treo trong Tây 6, chìa mở Tây 6 treo trong Đông 3, và chuỗi bắt đầu ở đó. Vậy ta dùng chìa treo trong Đông 12, bạn cặp là Tây 24. Chìa mở Đông 10 treo trong Tây 5, và chuỗi bắt đầu ở đó, nên bạn cặp là Tây 5. 2. Có hai chuỗi: Đông 0, Tây 1, Đông 2, Tây 3, ... và Tây 0, Đông 1, Tây 2, Đông 3, ... Bạn cặp lần lượt là Tây 1, 0, 3 và 2. 3. Chuỗi thì đi tiếp mãi, mà nhà chỉ có hữu hạn, nên có nhà gặp lại lần nữa. Nhà gặp lại đầu tiên phải là nhà xuất phát, vì mỗi nhà có không quá một lối quay lui. 4. Bước "không quá một lối quay lui". Hai chuỗi có thể gặp nhau ở nhà ấy, và khi đó các cặp vướng vào nhau. 5. Một bản thu nhỏ của đĩa tròn nằm gọn trong đĩa vuông, và một bản thu nhỏ của đĩa vuông nằm gọn trong đĩa tròn. Phép thu nhỏ là đơn ánh. Phần còn lại là việc của định lý.
:::

## Ghi chú lịch sử

**Người học trò đọc bản in thử.** Georg Cantor đã phát biểu định lý này mà chưa có chứng minh chặt chẽ. Năm 1896, Felix Bernstein, lúc ấy còn là học sinh trung học ở Halle và đến dự xê-mi-na của Cantor, xin được sửa bản in thử công trình mới của ông. Nhờ vậy Bernstein gặp định lý này, và năm 1897 tìm ra một chứng minh. Chứng minh ấy được in năm 1898 trong một cuốn sách của Émile Borel. Cùng năm đó, Ernst Schröder công bố một chứng minh của riêng mình, về sau người ta tìm thấy một lỗi trong đó.

*Nguồn: MacTutor History of Mathematics, "Felix Bernstein".*

**Một chứng minh bằng chuỗi.** Trong cuốn sách nhỏ về các con số, Richard Dedekind nghiên cứu các chuỗi của một hàm. Nhờ chúng ông chứng minh được chính định lý này.

*Nguồn: Stanford Encyclopedia of Philosophy, "The Early Development of Set Theory".*
